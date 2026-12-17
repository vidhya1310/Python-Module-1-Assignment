from django.db import models


class Restaurant(models.Model):
    """Represents a restaurant that offers menu items."""

    name = models.CharField(max_length=150)

    def __str__(self):
        return self.name


class MenuItem(models.Model):
    """Represents a single food or drink item on a restaurant's menu."""

    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name='menu_items',
    )
    name = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    category = models.CharField(max_length=100)
    available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.restaurant.name})"
