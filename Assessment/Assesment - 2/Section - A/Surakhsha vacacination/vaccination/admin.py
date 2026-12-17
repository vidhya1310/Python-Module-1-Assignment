
from django.contrib import admin
from .models import Slot, Booking


@admin.register(Slot)
class SlotAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'vaccine_type',
        'date',
        'time',
        'total_seats',
        'booked_seats',
    )

    list_filter = ('vaccine_type', 'date')


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'customer_name',
        'phone',
        'slot',
        'qty',
        'total_amount',
        'created_at',
    )

    list_filter = ('created_at',)
    search_fields = ('customer_name', 'phone')
