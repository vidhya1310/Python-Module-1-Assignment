from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = "Create or update the staff_demo account."

    def add_arguments(self, parser):
        parser.add_argument("--password", default="StaffDemo@123")

    def handle(self, *args, **options):
        password = options["password"]
        if not password:
            raise CommandError("A non-empty password is required.")
        User = get_user_model()
        user, created = User.objects.get_or_create(
            username="staff_demo",
            defaults={"is_staff": True, "is_active": True},
        )
        user.is_staff = True
        user.is_active = True
        user.set_password(password)
        user.save()
        action = "created" if created else "updated"
        self.stdout.write(self.style.SUCCESS(
            f"staff_demo {action}. Password set to the supplied value."
        ))
