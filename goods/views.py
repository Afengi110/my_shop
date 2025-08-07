from django.shortcuts import render
from .models import Etblaptop,Console,Myphone
from haystack.forms import SearchForm
from haystack.query import SearchQuerySet

# Create your views here.
def laptop(request):
    sort_by = request.GET.get('sort', 'price')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    min_rating=request.GET.get('min_rating')
    max_rating=request.GET.get('max_rating')

    order = {'price_asc': 'price', 'price_desc': '-price','rating_asc':'rating','rating_desc':'-rating'}.get(sort_by, 'price')

    products = Etblaptop.objects.all()

    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)
    if  min_rating:
        products =products.filter(rating__gte= min_rating)
    if  max_rating:
        products =products.filter(rating__gte= max_rating)

    products = products.order_by(order)

    context = {
        'products': products,
        'min_price': min_price,
        'max_price': max_price,
        'max_rating': max_rating,
        'min_rating': min_rating
    }

    return render(request, 'goods/laptop.html', context)


def laptop_detail(request,pk):
    lap=Etblaptop.objects.get(pk=pk)
    return render(request,'goods/laptop_detail.html',{'lap':lap})

"""/////////////////////////////////////////////////////////////////////////////////////"""

def console(request):
    sort_by = request.GET.get('sort', 'price')
    min_price=request.GET.get('min_price')
    max_price=request.GET.get('max_price')
    min_rating=request.GET.get('min_rating')
    max_rating=request.GET.get('max_rating')
    order = {'price_asc': 'price', 'price_desc': '-price', 'rating_asc': 'rating', 'rating_desc': '-rating'}.get(
        sort_by, 'price')
    show_c=Console.objects.all()
    if min_price:
        show_c = show_c.filter(price__gte=min_price)
    if max_price:
        show_c = show_c.filter(price__lte=max_price)
    if min_rating:
        show_c = show_c.filter(rating__gte=min_rating)
    if max_rating:
        show_c =show_c.filter(rating__gte=max_rating)

    show_c = show_c.order_by(order)
    con_context = {
        'show_c': show_c,
        'min_price': min_price,
        'max_price': max_price,
        'max_rating': max_rating,
        'min_rating': min_rating
    }
    return render(request,'goods/console.html',con_context)

def console_detail(request,pk):
    console_d=Console.objects.get(pk=pk)
    return render(request,'goods/console_detail.html',{'console_d':console_d})


"""/////////////////////////////////////////////////////////////////////////////////////"""

def phone(request):
    sort_by = request.GET.get('sort', 'price')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    min_rating = request.GET.get('min_rating')
    max_rating = request.GET.get('max_rating')
    order = {'price_asc': 'price', 'price_desc': '-price', 'rating_asc': 'rating', 'rating_desc': '-rating'}.get(
        sort_by, 'price')
    show_p=Myphone.objects.all()
    if min_price:
        show_p=show_p.filter(price__gte=min_price)
    if max_price:
        show_p=show_p.filter(price__lte=max_price)
    if min_rating:
        show_p = show_p.filter(rating__gte=min_rating)
    if max_rating:
        show_p = show_p.filter(rating__gte=max_rating)
    show_p=show_p.order_by(order)
    phone_context = {
        'show_p': show_p,
        'min_price': min_price,
        'max_price': max_price,
        'max_rating': max_rating,
        'min_rating': min_rating
    }

    return render(request,'goods/phone.html',phone_context)

def phone_detail(request,pk):
    phone_d=Myphone.objects.get(pk=pk)
    return render(request,'goods/phone_detail.html',{'phone_d':phone_d})

"""/////////////////////////////////////////////////////////////////////////////////////"""
def search(request):
    query = request.GET.get('q', '')
    results = SearchQuerySet().filter(content=query) if query else []

    result_with_types = [
        {
            'object': result.object,
            'type': type(result.object).__name__.strip()
        }
        for result in results
    ]

    return render(request, 'goods/search.html', {
        'results': result_with_types,
        'query': query,
    })
