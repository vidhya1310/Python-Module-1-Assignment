# Generated for the Section B vaccination booking API.
import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Slot",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=150)),
                ("type", models.PositiveSmallIntegerField(choices=[(1, "Type 1"), (2, "Type 2"), (3, "Type 3")])),
                ("date", models.DateField()),
                ("seats", models.PositiveIntegerField()),
            ],
            options={"ordering": ["date", "id"]},
        ),
        migrations.CreateModel(
            name="Booking",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120)),
                ("phone", models.CharField(max_length=10)),
                ("qty", models.PositiveIntegerField()),
                ("home", models.BooleanField(default=False)),
                ("amount", models.DecimalField(decimal_places=2, max_digits=10)),
                ("status", models.CharField(choices=[("booked", "Booked"), ("cancelled", "Cancelled")], default="booked", max_length=12)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("slot", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="bookings", to="bookings.slot")),
            ],
            options={"ordering": ["id"]},
        ),
    ]
