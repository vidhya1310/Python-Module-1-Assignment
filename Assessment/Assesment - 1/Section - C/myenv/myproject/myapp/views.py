
# IMPORTS

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.db import transaction

from decimal import Decimal
from pathlib import Path

import razorpay

from .models import Restaurant, MenuItem, Order, OrderItem, CustomerProfile
from .forms import UserProfileForm, CustomerProfileForm
import traceback

# HOME PAGE

def home(request):
    return render(request, 'home.html')


# USER REGISTRATION

def register(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'register.html')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return render(request, 'register.html')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists.')
            return render(request, 'register.html')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        CustomerProfile.objects.create(user=user)

        messages.success(request, 'Registration successful. Please login.')
        return redirect('login')

    return render(request, 'register.html')


# USER LOGIN

def user_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('home')

        messages.error(request, 'Invalid username or password.')

    return render(request, 'login.html')


# USER LOGOUT

@login_required
def user_logout(request):

    logout(request)

    return redirect('home')


# RESTAURANT LIST

def restaurant_list(request):

    restaurants = Restaurant.objects.filter(is_active=True)

    return render(request, 'restaurants.html', {
        'restaurants': restaurants
    })


# RESTAURANT MENU

def menu_list(request, restaurant_id):

    restaurant = get_object_or_404(
        Restaurant,
        id=restaurant_id,
        is_active=True
    )

    menu_items = MenuItem.objects.filter(
        restaurant=restaurant,
        is_available=True
    )

    return render(request, 'menu.html', {
        'restaurant': restaurant,
        'menu_items': menu_items
    })


# ADD ITEM TO CART

def add_cart(request, item_id):

    menu_item = get_object_or_404(
        MenuItem,
        id=item_id,
        is_available=True
    )

    cart = request.session.get('cart', {})

    cart_restaurant = request.session.get('cart_restaurant')

    # Allow items from only one restaurant
    if cart_restaurant and str(cart_restaurant) != str(menu_item.restaurant.id):

        messages.error(
            request,
            'Please checkout your current cart before selecting another restaurant.'
        )

        return redirect('cart')

    item_id = str(menu_item.id)

    cart[item_id] = cart.get(item_id, 0) + 1

    request.session['cart'] = cart
    request.session['cart_restaurant'] = menu_item.restaurant.id

    messages.success(request, 'Item added to cart.')

    return redirect('cart')


# CART PAGE

def cart(request):

    cart_data = request.session.get('cart', {})

    cart_items = []
    cart_total = Decimal('0.00')

    for item_id, quantity in cart_data.items():

        menu_item = MenuItem.objects.filter(
            id=item_id,
            is_available=True
        ).first()

        if menu_item:

            item_total = menu_item.price * quantity

            cart_items.append({
                'item': menu_item,
                'quantity': quantity,
                'item_total': item_total
            })

            cart_total += item_total

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'cart_total': cart_total
    })


# REMOVE ITEM FROM CART

def remove_cart(request, item_id):

    cart_data = request.session.get('cart', {})

    item_id = str(item_id)

    if item_id in cart_data:
        del cart_data[item_id]

    request.session['cart'] = cart_data

    if not cart_data:
        request.session.pop('cart_restaurant', None)

    return redirect('cart')


# UPDATE CART QUANTITY

def update_cart(request, item_id):

    if request.method == 'POST':

        cart_data = request.session.get('cart', {})

        item_id = str(item_id)

        if item_id in cart_data:

            action = request.POST.get('action')

            if action == 'increase':
                cart_data[item_id] += 1

            elif action == 'decrease':

                cart_data[item_id] -= 1

                if cart_data[item_id] <= 0:
                    del cart_data[item_id]

        request.session['cart'] = cart_data

        if not cart_data:
            request.session.pop('cart_restaurant', None)

    return redirect('cart')


# CHECKOUT AND CREATE RAZORPAY ORDER

@login_required
def checkout(request):

    cart_data = request.session.get('cart', {})

    if not cart_data:
        messages.error(request, 'Your cart is empty.')
        return redirect('restaurants')

    cart_items = []
    total = Decimal('0.00')
    restaurant = None

    # Calculate total amount
    for item_id, quantity in cart_data.items():

        menu_item = MenuItem.objects.filter(
            id=item_id,
            is_available=True
        ).first()

        if menu_item is None:
            messages.error(request, 'A food item is unavailable.')
            return redirect('cart')

        if restaurant is None:
            restaurant = menu_item.restaurant

        if menu_item.restaurant_id != restaurant.id:
            messages.error(request, 'Select items from one restaurant.')
            return redirect('cart')

        item_total = menu_item.price * quantity

        total += item_total

        cart_items.append({
            'item': menu_item,
            'quantity': quantity,
            'item_total': item_total
        })

    # Convert rupees into paise
    amount_in_paise = int(total * 100)

    try:

        # Create Razorpay client
        client = razorpay.Client(
            auth=(
                settings.RAZORPAY_KEY_ID,
                settings.RAZORPAY_KEY_SECRET
            )
        )

        # Create Razorpay order
        razorpay_order = client.order.create(data={
            'amount': amount_in_paise,
            'currency': 'INR',
            'receipt': 'dinequick_' + str(request.user.id)
        })

        # Save payment information in session
        request.session['razorpay_order_id'] = razorpay_order['id']
        request.session['pending_total'] = str(total)
        request.session['pending_restaurant_id'] = restaurant.id

        return render(request, 'checkout.html', {
            'cart_items': cart_items,
            'cart_total': total,
            'razorpay_order_id': razorpay_order['id'],
            'razorpay_key_id': settings.RAZORPAY_KEY_ID,
            'razorpay_amount': amount_in_paise
        })
    except Exception as e:

        print("RAZORPAY CHECKOUT ERROR:")
        traceback.print_exc()

        messages.error(request, 'Payment setup failed: ' + str(e))

        return render(request, 'cart.html', {
            'cart_items': cart_items,
            'cart_total': total
    })


# VERIFY RAZORPAY PAYMENT AND SAVE ORDER

@login_required
def verify_razorpay_payment(request):

    if request.method != 'POST':
        return redirect('cart')

    # Get payment details from Razorpay
    payment_id = request.POST.get('razorpay_payment_id')
    razorpay_order_id = request.POST.get('razorpay_order_id')
    signature = request.POST.get('razorpay_signature')

    # Check payment details
    if not payment_id or not razorpay_order_id or not signature:
        messages.error(request, 'Payment details are missing.')
        return redirect('cart')

    # Check order ID with session
    saved_order_id = request.session.get('razorpay_order_id')

    if razorpay_order_id != saved_order_id:
        messages.error(request, 'Invalid payment order.')
        return redirect('cart')

    try:

        client = razorpay.Client(
            auth=(
                settings.RAZORPAY_KEY_ID,
                settings.RAZORPAY_KEY_SECRET
            )
        )

        # Verify payment signature
        client.utility.verify_payment_signature({
            'razorpay_order_id': razorpay_order_id,
            'razorpay_payment_id': payment_id,
            'razorpay_signature': signature
        })

        # Get saved order details
        total = Decimal(request.session['pending_total'])

        restaurant_id = request.session['pending_restaurant_id']

        restaurant = get_object_or_404(
            Restaurant,
            id=restaurant_id
        )

        cart_data = request.session.get('cart', {})

        with transaction.atomic():

            # Create order after successful payment verification
            order = Order.objects.create(
                customer=request.user,
                restaurant=restaurant,
                total_amount=total
            )

            # Create order items
            for item_id, quantity in cart_data.items():

                menu_item = get_object_or_404(
                    MenuItem,
                    id=item_id,
                    is_available=True,
                    restaurant=restaurant
                )

                OrderItem.objects.create(
                    order=order,
                    menu_item=menu_item,
                    quantity=quantity,
                    price=menu_item.price
                )

        # Send confirmation email
        if request.user.email:

            send_mail(
                subject='DineQuick Order Confirmation',

                message=(
                    f'Hello {request.user.username},\n'
                    f'Your order #{order.id} has been placed successfully.\n'
                    f'Payment ID: {payment_id}\n'
                    f'Total Amount: Rs. {total}'
                ),

                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[request.user.email],
                fail_silently=True
            )

        # Save order details in text file
        log_file = Path(settings.BASE_DIR) / 'orders_log.txt'

        file = None

        try:

            file = open(log_file, 'a', encoding='utf-8')

            file.write(
                f'Order ID: {order.id}, '
                f'Customer: {request.user.username}, '
                f'Payment ID: {payment_id}, '
                f'Total: Rs. {total}\n'
            )

        except Exception as e:

            print('Log file error:', e)

        finally:

            if file:
                file.close()

        # Clear cart after successful payment
        request.session['cart'] = {}

        request.session.pop('cart_restaurant', None)
        request.session.pop('razorpay_order_id', None)
        request.session.pop('pending_total', None)
        request.session.pop('pending_restaurant_id', None)

        messages.success(request, 'Payment successful! Order placed.')

        return render(request, 'order_success.html', {
            'order': order,
            'payment_id': payment_id
        })

    except Exception as e:

        messages.error(
            request,
            'Payment verification failed: ' + str(e)
        )

        return redirect('cart')


# ORDER SUCCESS PAGE

@login_required
def order_success(request):

    return render(request, 'order_success.html')


# MY ORDERS

@login_required
def my_orders(request):

    orders = Order.objects.filter(
        customer=request.user
    ).order_by('-order_date')

    return render(request, 'my_orders.html', {
        'orders': orders
    })


# CUSTOMER PROFILE

@login_required
def profile(request):

    customer_profile, created = CustomerProfile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':

        user_form = UserProfileForm(
            request.POST,
            instance=request.user
        )

        profile_form = CustomerProfileForm(
            request.POST,
            request.FILES,
            instance=customer_profile
        )

        if user_form.is_valid() and profile_form.is_valid():

            user_form.save()
            profile_form.save()

            messages.success(request, 'Profile updated successfully.')

            return redirect('profile')

    else:

        user_form = UserProfileForm(instance=request.user)

        profile_form = CustomerProfileForm(
            instance=customer_profile
        )

    return render(request, 'profile.html', {
        'user_form': user_form,
        'profile_form': profile_form
    })
