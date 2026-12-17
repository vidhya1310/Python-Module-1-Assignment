from decimal import Decimal, InvalidOperation
from django.http import JsonResponse
from django.views.decorators.http import require_GET
from .models import MenuItem, Restaurant


@require_GET
def restaurant_menu_api(request, restaurant_id):
    # Check if the user is logged in; return 403 JSON instead of redirecting
    if not request.user.is_authenticated:
        return JsonResponse({"error": "Authentication required"}, status=403)

    # Fetch the restaurant or return 404 JSON if it does not exist
    try:
        restaurant = Restaurant.objects.get(id=restaurant_id)
    except Restaurant.DoesNotExist:
        return JsonResponse({"error": "Restaurant not found"}, status=404)

    # Query available menu items for this restaurant using Django ORM
    menu_items = MenuItem.objects.filter(
        restaurant=restaurant,
        available=True,
    ).order_by("id")

    # Validate and apply optional max_price filter even if passed as empty string
    if "max_price" in request.GET:
        raw_max_price = request.GET.get("max_price", "").strip()
        if not raw_max_price:
            return JsonResponse({"error": "max_price cannot be empty"}, status=400)

        try:
            max_price_val = Decimal(raw_max_price)
        except InvalidOperation:
            return JsonResponse({"error": "max_price must be a valid number"}, status=400)

        # Reject non-finite values like NaN or Infinity, and reject negative values
        if not max_price_val.is_finite():
            return JsonResponse({"error": "max_price must be a finite number"}, status=400)

        if max_price_val < 0:
            return JsonResponse({"error": "max_price cannot be negative"}, status=400)

        menu_items = menu_items.filter(price__lte=max_price_val)

    # Build JSON response list
    items_data = [
        {
            "name": item.name,
            "price": float(item.price),
            "category": item.category,
        }
        for item in menu_items
    ]

    return JsonResponse({"restaurant": restaurant.name, "menu_items": items_data}, status=200)
