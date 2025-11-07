from django.urls import path
from . import views

app_name = 'payment'

urlpatterns = [
    path('', views.checkout_view, name='checkout'),
    path('verify/', views.verify_payment_view, name='verify-payment'),
    path('orderplaced/', views.order_placed, name='order_placed'),
]
