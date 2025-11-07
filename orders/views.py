from django.shortcuts import render
from .models import Orders

def user_orders(request):
    user_id = request.user.id 
    orders = Orders.objects.filter(user_id=user_id).filter(billing_status=True)
    return orders
