from django.shortcuts import render, get_object_or_404
from .models import Product, Category, Collection


def all_products(request):
    products = Product.products.all()
    context = {'products': products}
    return render(request, 'store/home.html', context)

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    context = {'product': product}
    return render(request, 'store/products/item.html', context)

def category_list(request, category_slug):
    category = get_object_or_404(Category, slug=category_slug)
    products = Product.objects.filter(category=category)
    context = {
        'category': category,
        'products': products
    }
    return render(request, 'store/products/category.html', context)

def collection_list(request, collection_slug):
    collection = get_object_or_404(Collection, slug=collection_slug)
    products = Product.objects.filter(collection=collection)
    context = {
        'collection': collection,
        'products': products
    }
    return render(request, 'store/products/collection.html', context)
