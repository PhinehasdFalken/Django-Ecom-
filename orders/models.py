from django.db import models
from decimal import Decimal
import secrets

from users.models import NewUser
from store.models import Product 

class Orders(models.Model):
    user = models.ForeignKey(NewUser, on_delete=models.CASCADE, related_name='order_user')
    fullname = models.CharField(max_length=50)
    address = models.CharField(max_length=250)
    state = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    post_code = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    total_paid = models.DecimalField(max_digits=12, decimal_places=2)
    reference = models.CharField(max_length=200, null=True)
    billing_status = models.BooleanField(default=False)

    class Meta:
        ordering = ('-created_at',)
        verbose_name_plural = 'Orders'

    def __str__(self):
        return str(self.created_at)
    

class OrderItem(models.Model):
    order = models.ForeignKey(Orders, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='order_items')
    price = models.DecimalField(max_digits=12, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return str(self.id)
    
    class Meta:
        verbose_name_plural = 'Ordered items'
