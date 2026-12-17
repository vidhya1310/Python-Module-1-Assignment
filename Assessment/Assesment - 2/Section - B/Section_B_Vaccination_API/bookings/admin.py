from django.contrib import admin
from .models import Slot, Booking


@admin.register(Slot)
class SlotAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "type", "date", "seats", "display_seats_left")
    list_filter = ("type", "date")
    search_fields = ("title",)

    @admin.display(description="Seats left")
    def display_seats_left(self, obj):
        return obj.seats_left


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "phone", "slot", "qty", "amount", "status", "created_at")
    list_filter = ("status", "slot__type", "created_at")
    search_fields = ("name", "phone", "slot__title")
    readonly_fields = ("amount", "created_at")
