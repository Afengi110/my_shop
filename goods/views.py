from django.shortcuts import render
from .models import Etblaptop,Console,Myphone
from haystack.forms import SearchForm
from haystack.query import SearchQuerySet

# Create your views here.
def laptop(request):
    sort_by = request.GET.get('sort', 'price')
    if sort_by == 'price_asc':
        order = 'price'
    elif sort_by == 'price_desc':
        order = '-price'
    elif sort_by == 'rating_asc':
        order = 'rating'
    elif sort_by == 'rating_desc':
        order = '-rating'
    else:
        order = 'price'  # Значение по умолчанию

    products = Etblaptop.objects.all().order_by(order)
    return render(request, 'goods/laptop.html', {'products': products})

def laptop_detail(request,pk):
    lap=Etblaptop.objects.get(pk=pk)
    return render(request,'goods/laptop_detail.html',{'lap':lap})

"""/////////////////////////////////////////////////////////////////////////////////////"""

def console(request):
    sort_by = request.GET.get('sort', 'price')
    if sort_by == 'price_asc':
        order = 'price'
    elif sort_by == 'price_desc':
        order = '-price'
    elif sort_by == 'rating_asc':
        order = 'rating'
    elif sort_by == 'rating_desc':
        order = '-rating'
    else:
        order = 'price'
    show_c=Console.objects.all().order_by(order)
    return render(request,'goods/console.html',{'show_c':show_c})

def console_detail(request,pk):
    console_d=Console.objects.get(pk=pk)
    return render(request,'goods/console_detail.html',{'console_d':console_d})


"""/////////////////////////////////////////////////////////////////////////////////////"""

def phone(request):
    sort_by = request.GET.get('sort', 'price')
    if sort_by == 'price_asc':
        order = 'price'
    elif sort_by == 'price_desc':
        order = '-price'
    elif sort_by == 'rating_asc':
        order = 'rating'
    elif sort_by == 'rating_desc':
        order = '-rating'
    else:
        order = 'price'
    show_p=Myphone.objects.all().order_by(order)
    return render(request,'goods/phone.html',{'show_p':show_p})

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