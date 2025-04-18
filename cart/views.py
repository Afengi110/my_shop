from django.shortcuts import redirect, get_object_or_404
from django.contrib.contenttypes.models import ContentType
from django.shortcuts import render
from .models import CartItem
from .utils import get_or_create_cart

def add_to_cart(request, model, object_id):
    content_type = get_object_or_404(ContentType, model=model)
    product = content_type.get_object_for_this_type(id=object_id)
    cart = get_or_create_cart(request)

    item, created = CartItem.objects.get_or_create(
        cart=cart,
        content_type=content_type,
        object_id=object_id
    )
    if not created:
        item.quantity += 1
        item.save()

    return redirect('cart_detail')

def cart_detail(request):
    cart = get_or_create_cart(request)
    return render(request, 'cart/detail.html', {'cart': cart})

def remove_from_cart(request, item_id):
    item=get_object_or_404(CartItem,id=item_id)
    item.delete()
    return redirect('cart_detail')
