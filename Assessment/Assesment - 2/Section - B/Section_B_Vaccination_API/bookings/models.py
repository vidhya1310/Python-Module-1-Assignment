from django.db import models
from django.db.models import Sum


class Slot(models.Model):
    TYPE_CHOICES = [(1, "Type 1"), (2, "Type 2"), (3, "Type 3")]

    title = models.CharField(max_length=150)
    type = models.PositiveSmallIntegerField(choices=TYPE_CHOICES)
    date = models.DateField()
    seats = models.PositiveIntegerField()

    class Meta:
        ordering = ["date", "id"]

    def __str__(self):
        return f"{self.title} ({self.date})"

    @property
    def seats_left(self):
        booked = self.bookings.filter(status=Booking.STATUS_BOOKED).aggregate(
            total=Sum("qty")
        )["total"] or 0
        return self.seats - booked


class Booking(models.Model):
    STATUS_BOOKED = "booked"
    STATUS_CANCELLED = "cancelled"
    STATUS_CHOICES = [
        (STATUS_BOOKED, "Booked"),
        (STATUS_CANCELLED, "Cancelled"),
    ]

    slot = models.ForeignKey(Slot, on_delete=models.PROTECT, related_name="bookings")
    name = models.CharField(max_length=120)
    phone = models.CharField(max_length=10)
    qty = models.PositiveIntegerField()
    home = models.BooleanField(default=False)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default=STATUS_BOOKED)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return f"{self.name} - {self.slot.title} ({self.status})"
