from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth import login, authenticate, logout
from django.template.loader import render_to_string
from django.contrib.sites.shortcuts import get_current_site
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode
from django.contrib.auth.decorators import login_required

from .token import account_activation_token
from .models import NewUser
from .forms import RegistrationForm, AccountAuthenticationForm, UserEditForm, ProfileEditForm
from orders.views import user_orders

# Create your views here.
@login_required
def dashboard(request):
    orders = user_orders(request)
    context = {'orders': orders}
    return render(request, 'account/user/dashboard.html', context)


def account_register(request, *args, **kwargs):
    user = request.user
    if user.is_authenticated:
        return HttpResponse(f"You are already authenticated as {user.email}.")
    context = {}

    if request.POST:
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.email = form.cleaned_data['email']
            user.set_password(form.cleaned_data['password1'])
            user.is_active = False
            user.save()
            # Setup email
            current_site = get_current_site(request)
            subject = 'Activate Your Account'
            message = render_to_string('account/registration/account_activation_email.html', {
                'user': user,
                'domain': current_site.domain,
                'uid': urlsafe_base64_encode(force_bytes(user.pk)),
                'token': account_activation_token.make_token(user),
            })
            user.email_user(subject=subject, message=message)
            return HttpResponse('registered successfully and activation email sent')

            # email = form.cleaned_data.get('email').lower()
            # raw_password = form.cleaned_data.get('password1')

            # account = authenticate(email=email, password=raw_password)
            # login(request, account)
            # destination = get_redirect_if_exists(request)
            # if destination: # if destination != None
            #     return redirect(destination)
            # return redirect('home')
        else:
            # returning the registration form back to the template if form is not valid(there are errors) 
            context['registration_form'] = form

    else:
        form = RegistrationForm()
        context['registration_form'] = form

    return render(request, 'account/registration/register.html', context)


def account_activate(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = NewUser.objects.get(pk=uid)
    except():
        pass
    if user is not None and account_activation_token.check_token(user, token):
        user.is_active = True
        user.save()
        backend = 'django.contrib.auth.backends.AllowAllUsersModelBackend'
        login(request, user, backend=backend)
        return redirect('account:dashboard')
    else:
        return render(request, 'account/registration/activation_invalid.html')


def login_view(request, *args, **kwargs):
    user = request.user
    if user.is_authenticated:
        return redirect('store:all_products')
    context = {}

    if request.POST:
        form = AccountAuthenticationForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')
            user = authenticate(email=email, password=password)
            if user: # if user != None(if there is a user with the inputed email & password in the database)
                login(request, user)
                destination = get_redirect_if_exists(request)
                if destination: # if destination != None
                    return redirect(destination)
                return redirect('account:dashboard')
        else:
            # returning the login form back to the template if form is not valid(there are errors) 
            context['login_form'] = form

    return render(request, 'account/registration/login.html', context)


@login_required
def logout_view(request):
    logout(request)
    return redirect('account:login')


@login_required
def edit_details(request):
    user = request.user
    profile = user.profile

    if request.POST:
        user_form = UserEditForm(request.POST, instance=user)
        profile_form = ProfileEditForm(request.POST, request.FILES, instance=profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, f'Your account has been updated!')
            return redirect('account:dashboard')
    else:
        user_form = UserEditForm( instance=user)
        profile_form = ProfileEditForm( instance=profile)

    context = {
        'user_form': user_form,
        'profile_form': profile_form
    }
    return render(request, 'account/user/edit_details.html', context)


@login_required
def delete_user(request):
    user = NewUser.objects.get(user_name=request.user)
    user.is_active = False
    user.save()
    logout(request)
    return redirect('account:delete_confirmation')


def get_redirect_if_exists(request):
    redirect = None
    if request.GET:
        if request.GET.get('next'):
            redirect = str(request.GET.get('next'))
    return redirect
