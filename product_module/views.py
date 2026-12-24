from django.http import Http404
from django.shortcuts import render, get_object_or_404
from .models import Product
from django.http import Http404
from django.db.models import Avg

# Create your views here.

def product_list(request):
    products = Product.objects.all().order_by('-id')
    return render(request,'product_module/product_list.html',{
        'products':products,
        'number_of_products':products.count(),
        'average_website_rating': products.aggregate(Avg('rating'))
    })

def product_detail(request,product_id):
    # try:
    #     product_IDS = Product.objects.get(id=product_id)
    # except:
    #     raise Http404()
    product_IDS = get_object_or_404(Product,pk=product_id)
    return render(request,'product_module/product_detail.html',{'product':product_IDS})

def product_detail_slug(request, product_slug):
    product_slugs = get_object_or_404(Product,slug=product_slug)
    return render(request,'product_module/product_detail.html',{'product':product_slugs})