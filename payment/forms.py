from django import forms
from orders.models import Orders

class BillingForm(forms.ModelForm):
    class Meta:
        model = Orders
        fields = ['fullname', 'address', 'city', 'state', 'phone', 'post_code']