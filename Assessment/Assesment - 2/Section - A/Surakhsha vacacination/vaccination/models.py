from django.db import models
from django.contrib.auth.models import User


class Slot(models.Model):

    VACCINE_CHOICES = [
        ('flu', 'Flu Vaccine'),
        ('child', 'Child Vaccine'),
        ('travel', 'Travel Vaccine'),
    ]

    vaccine_type = models.CharField(
        max_length=20,
        choices=VACCINE_CHOICES
    )

    date = models.DateField()
    time = models.TimeField()

    total_seats = models.PositiveIntegerField()
    booked_seats = models.PositiveIntegerField(default=0)

    def available_seats(self):
        return self.total_seats - self.booked_seats

    def __str__(self):
        return f"{self.get_vaccine_type_display()} - {self.date}"


class Booking(models.Model):

    slot = models.ForeignKey(
        Slot,
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    customer_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)

    qty = models.PositiveIntegerField()

    home_visit = models.BooleanField(default=False)

    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.customer_name
