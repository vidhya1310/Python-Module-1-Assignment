
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Sum
from django.utils import timezone
from datetime import date

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .models import Slot, Booking
from .serializers import SlotSerializer, BookingSerializer
from .utils import calculate_price


# ==================================
# API 1: View All Available Slots
# ==================================

@api_view(['GET'])
@permission_classes([AllowAny])
def slot_api(request):

    slots = Slot.objects.all().order_by('date', 'time')

    serializer = SlotSerializer(slots, many=True)

    return Response({
        'success': True,
        'data': serializer.data
    })


# ==================================
# API 2: Create Booking
# ==================================

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def booking_api(request):

    serializer = BookingSerializer(data=request.data)

    if not serializer.is_valid():
        return Response({
            'success': False,
            'message': 'Validation failed',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)

    qty = serializer.validated_data['qty']
    slot_id = serializer.validated_data['slot'].id
    home_visit = serializer.validated_data['home_visit']

    try:

        with transaction.atomic():

            slot = Slot.objects.select_for_update().get(
                id=slot_id
            )

            if qty > slot.available_seats():
                return Response({
                    'success': False,
                    'message': f"Only {slot.available_seats()} seats left."
                }, status=status.HTTP_400_BAD_REQUEST)

            total = calculate_price(
                slot.vaccine_type,
                qty,
                home_visit
            )

            booking = serializer.save(
                user=request.user,
                total_amount=total
            )

            slot.booked_seats += qty
            slot.save(update_fields=['booked_seats'])

        return Response({
            'success': True,
            'message': 'Booking created successfully',
            'data': BookingSerializer(booking).data
        }, status=status.HTTP_201_CREATED)

    except Slot.DoesNotExist:

        return Response({
            'success': False,
            'message': 'Slot not found'
        }, status=status.HTTP_404_NOT_FOUND)

    except ValueError as e:

        return Response({
            'success': False,
            'message': str(e)
        }, status=status.HTTP_400_BAD_REQUEST)


# ==================================
# API 3: Daily Collection
# ==================================

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def daily_collection_api(request):

    selected_date = request.query_params.get(
        'date',
        timezone.localdate().isoformat()
    )

    try:
        date.fromisoformat(selected_date)

    except ValueError:
        return Response({
            'success': False,
            'message': 'Invalid date format. Use YYYY-MM-DD.'
        }, status=status.HTTP_400_BAD_REQUEST)

    bookings = Booking.objects.filter(
        created_at__date=selected_date
    )

    total = bookings.aggregate(
        total=Sum('total_amount')
    )['total'] or 0

    return Response({
        'success': True,
        'date': selected_date,
        'total_bookings': bookings.count(),
        'total_collection': total
    })


# ==================================
# HTML 1: Dashboard
# ==================================

@login_required
def dashboard(request):

    total_bookings = Booking.objects.count()

    today_bookings = Booking.objects.filter(
        created_at__date=timezone.localdate()
    )

    today_collection = today_bookings.aggregate(
        total=Sum('total_amount')
    )['total'] or 0

    total_slots = Slot.objects.count()

    context = {
        'total_bookings': total_bookings,
        'today_bookings': today_bookings.count(),
        'today_collection': today_collection,
        'total_slots': total_slots,
    }

    return render(request, 'dashboard.html', context)


# ==================================
# HTML 2: View Slots
# ==================================

@login_required
def slot_list(request):

    slots = Slot.objects.all().order_by('date', 'time')

    return render(request, 'slots.html', {
        'slots': slots
    })


# ==================================
# HTML 3: Create Booking
# ==================================

@login_required
def create_booking(request):

    slots = Slot.objects.all().order_by('date', 'time')

    if request.method == 'POST':

        slot_id = request.POST.get('slot')
        name = request.POST.get('customer_name')
        phone = request.POST.get('phone')
        qty = int(request.POST.get('qty', 0))
        home_visit = request.POST.get('home_visit') == 'on'

        try:

            with transaction.atomic():

                slot = Slot.objects.select_for_update().get(
                    id=slot_id
                )

                if qty > 4:
                    raise ValueError(
                        "At most 4 people per booking."
                    )

                if qty < 1:
                    raise ValueError(
                        "Quantity must be at least 1."
                    )

                if qty > slot.available_seats():
                    raise ValueError(
                        f"Only {slot.available_seats()} seats left."
                    )

                total = calculate_price(
                    slot.vaccine_type,
                    qty,
                    home_visit
                )

                Booking.objects.create(
                    slot=slot,
                    user=request.user,
                    customer_name=name,
                    phone=phone,
                    qty=qty,
                    home_visit=home_visit,
                    total_amount=total
                )

                slot.booked_seats += qty
                slot.save(update_fields=['booked_seats'])

            return redirect('booking_list')

        except (ValueError, Slot.DoesNotExist) as e:

            return render(request, 'booking_form.html', {
                'slots': slots,
                'error': str(e)
            })

    return render(request, 'booking_form.html', {
        'slots': slots
    })


# ==================================
# HTML 4: Booking List
# ==================================

@login_required
def booking_list(request):

    bookings = Booking.objects.all().order_by('-created_at')

    return render(request, 'bookings.html', {
        'bookings': bookings
    })
