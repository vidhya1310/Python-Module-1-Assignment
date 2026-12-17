from datetime import date
from django.core.management.base import BaseCommand
from bookings.models import Slot


SEED_SLOTS = [
    (1, "Flu Morning", 1, date(2027, 1, 11), 6),
    (2, "Child Vaccines AM", 2, date(2027, 1, 11), 5),
    (3, "Travel Clinic", 3, date(2027, 1, 12), 8),
    (4, "Flu Evening", 1, date(2027, 1, 10), 10),
    (5, "Child Vaccines PM", 2, date(2027, 1, 13), 4),
    (6, "Travel Clinic Plus", 3, date(2027, 1, 14), 6),
]


class Command(BaseCommand):
    help = "Create or update the six Section B seed slots."

    def handle(self, *args, **options):
        for pk, title, slot_type, slot_date, seats in SEED_SLOTS:
            Slot.objects.update_or_create(
                id=pk,
                defaults={
                    "title": title, "type": slot_type,
                    "date": slot_date, "seats": seats,
                },
            )
        self.stdout.write(self.style.SUCCESS("Six seed slots are ready."))
