from decimal import Decimal
from cart.cart import Cart
from django.shortcuts import get_object_or_404, redirect, render
from django.http import JsonResponse

from orders.models import Orders, OrderItem
from .forms import BillingForm
from paystack.views import initialize_payment, verify_payment
from django.contrib.auth.decorators import login_required

def order_placed(request):
    cart = Cart(request)
    cart.clear()

    order = Orders.objects.filter(user=request.user).order_by('-id').first()
    order_reference = order.reference if order else None
    context = {'order_reference': order_reference}
    return render(request, 'payment/orderplaced.html', context)


@login_required
def checkout_view(request):
    cart = Cart(request)
    total = cart.get_total_price()
    # total = total.replace('.', '')
    total = total * 100
    total = int(total)
    print(total)

    if request.method == 'POST':
        form = BillingForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.total_paid = total
            order.save()

            email = request.user.email
            metadata = {
                'user_id': request.user.id,
                'order_id': order.id,
                }

            response_data = initialize_payment(request, amount=total, email=email, metadata=metadata)

            if response_data['status']:
                # access_code = response_data['data']['access_code']
                authorization_url = response_data['data']['authorization_url']
                print(authorization_url)
                return redirect(authorization_url)
                # return JsonResponse({'access_code': access_code})
            else:
                return JsonResponse({'error': response_data['message']}, status=400)
            
        else:
            return JsonResponse({'error': 'Invalid data'}, status=400)
        
    else:
        form = BillingForm()

        return render(request, 'payment/checkout.html', {'form': form, 'cart': cart})


def verify_payment_view(request):
    cart = Cart(request)
    reference = request.GET.get('reference')
    print(f"Transaction reference: {reference}")
    if not reference:
        return JsonResponse({'error': 'Transaction refrence is required'}, status=400)
    
    response_data = verify_payment(reference)
    if response_data['status']:
        payment_data = response_data['data']
        order_id = payment_data['metadata']['order_id']
        order = get_object_or_404(Orders, id=order_id)
        order.reference = reference
        order.billing_status = True

        # converting total_paid back to 2-decimal point value
        total_paid_decimal = Decimal(order.total_paid) / 100
        order.total_paid = total_paid_decimal
        order.save()

        for item in cart:
            OrderItem.objects.create(order_id=order_id, product=item['product'], price=item['price'], quantity=item['qty'])

        return redirect('payment:order_placed')
        # return JsonResponse({'message': 'Payment Successful'})
    else:
        return JsonResponse({'error': 'Payment verification failed'}, status=400)
