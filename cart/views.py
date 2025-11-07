from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse

from .cart import Cart
from store.models import Product

def cart_summary(request):
    cart = Cart(request)
    context = {'cart': cart}
    return render(request, 'cart/summary.html', context)

def cart_add(request):
    cart = Cart(request)
    if request.POST.get('action') == 'post':
        product_id = int(request.POST.get('productid'))
        product_qty = int(request.POST.get('productqty'))
        product = get_object_or_404(Product, id=product_id)
        cart.add(product=product, qty=product_qty)
        
        cart_qty = cart.__len__()
        response = JsonResponse({'qty': cart_qty})
        return response
    
def cart_delete(request):
    cart = Cart(request)
    if request.POST.get('action') == 'post':
        product_id = int(request.POST.get('productid'))
        cart.delete(product=product_id)

        cartqty = cart.__len__()
        cartsubtotal = cart.get_subtotal_price()
        carttotal = cart.get_total_price()
        response = JsonResponse({'qty': cartqty, 'subtotal':cartsubtotal, 'total': carttotal})
        return response
    
def cart_update(request):
    cart = Cart(request)
    if request.POST.get('action') == 'post':
        product_id = int(request.POST.get('productid'))
        product_qty = int(request.POST.get('productqty'))
        cart.update(product=product_id, qty=product_qty)

        cartqty = cart.__len__()
        cartsubtotal = cart.get_subtotal_price()
        carttotal = cart.get_total_price()
        itemtotal = cart.item_total(product=product_id)

        response = JsonResponse({'qty': cartqty, 'subtotal':cartsubtotal, 'total': carttotal, 'itemtotal': itemtotal})
        return response
