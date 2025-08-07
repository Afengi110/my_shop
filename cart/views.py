from django.shortcuts import redirect, get_object_or_404
from django.contrib.contenttypes.models import ContentType
from django.shortcuts import render
from .models import CartItem
from .models import  Cart
from .utils import get_or_create_cart
from django.contrib import messages

def add_to_cart(request, model, object_id):
    content_type = get_object_or_404(ContentType, model=model)
    cart = get_or_create_cart(request)

    item, created = CartItem.objects.get_or_create(
        cart=cart,
        content_type=content_type,
        object_id=object_id
    )
    if not request.user.is_authenticated:
        return redirect('login')
    if not created:
        item.quantity += 1
        item.save()


    return redirect('cart_detail')

def cart_detail(request):
    cart = get_object_or_404(Cart, user=request.user)


    total = 0
    for item in cart.items.all():
        total += item.quantity * item.content_object.price


    context = {
        'cart': cart,
        'total_price': total,
    }
    return render(request, 'cart/detail.html', context)

def remove_from_cart(request, item_id):
    item=get_object_or_404(CartItem,id=item_id)
    item.delete()
    return redirect('cart_detail')

"""////////////////////////////////////////////////////////////////"""

def purchase(request):
    cart = get_object_or_404(Cart, user=request.user)

    if request.method == 'POST':
        cart.items.all().delete()

        messages.success(request, 'Спасибо за заказ!')
        return redirect('home')

    return render(request, 'cart/purchase.html', {'cart': cart})

