
from rest_framework import serializers
from .models import Slot, Booking


class SlotSerializer(serializers.ModelSerializer):

    available_seats = serializers.IntegerField(
        read_only=True
    )

    class Meta:
        model = Slot
        fields = '__all__'


class BookingSerializer(serializers.ModelSerializer):

    total_amount = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        read_only=True
    )

    class Meta:
        model = Booking

        fields = [
            'id',
            'slot',
            'customer_name',
            'phone',
            'qty',
            'home_visit',
            'total_amount',
            'created_at',
        ]

        read_only_fields = [
            'total_amount',
            'created_at',
        ]

    def validate_qty(self, value):

        if value > 4:
            raise serializers.ValidationError(
                "At most 4 people per booking."
            )

        if value < 1:
            raise serializers.ValidationError(
                "Quantity must be at least 1."
            )

        return value
