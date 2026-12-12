from django.contrib.auth.models import User
from django.test import TestCase
from .models import MenuItem, Restaurant


class RestaurantMenuAPITests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="student", password="password123")
        self.restaurant1 = Restaurant.objects.create(name="Spice Garden")
        self.restaurant2 = Restaurant.objects.create(name="Ocean Breeze")

        # Available items for restaurant 1
        self.item1 = MenuItem.objects.create(
            restaurant=self.restaurant1,
            name="Paneer Tikka",
            price="180.00",
            category="Starter",
            available=True,
        )
        self.item2 = MenuItem.objects.create(
            restaurant=self.restaurant1,
            name="Butter Naan",
            price="40.00",
            category="Bread",
            available=True,
        )
        self.item3 = MenuItem.objects.create(
            restaurant=self.restaurant1,
            name="Royal Thali",
            price="350.00",
            category="Main Course",
            available=True,
        )
        # Unavailable item for restaurant 1
        self.unavailable_item = MenuItem.objects.create(
            restaurant=self.restaurant1,
            name="Seasonal Mango Lassi",
            price="90.00",
            category="Beverage",
            available=False,
        )
        # Available item for restaurant 2
        self.other_restaurant_item = MenuItem.objects.create(
            restaurant=self.restaurant2,
            name="Grilled Fish",
            price="250.00",
            category="Main Course",
            available=True,
        )

    def test_1_unauthenticated_user_returns_403(self):
        response = self.client.get(f"/api/menu/{self.restaurant1.id}/")
        self.assertEqual(response.status_code, 403)
        self.assertEqual(response.json(), {"error": "Authentication required"})

    def test_2_authenticated_user_returns_200(self):
        self.client.force_login(self.user)
        response = self.client.get(f"/api/menu/{self.restaurant1.id}/")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["restaurant"], "Spice Garden")
        self.assertEqual(len(data["menu_items"]), 3)
        for item in data["menu_items"]:
            self.assertEqual(set(item.keys()), {"name", "price", "category"})

    def test_3_only_available_menu_items_returned(self):
        self.client.force_login(self.user)
        response = self.client.get(f"/api/menu/{self.restaurant1.id}/")
        self.assertEqual(response.status_code, 200)
        names = [item["name"] for item in response.json()["menu_items"]]
        self.assertNotIn("Seasonal Mango Lassi", names)

    def test_4_other_restaurant_items_not_returned(self):
        self.client.force_login(self.user)
        response = self.client.get(f"/api/menu/{self.restaurant1.id}/")
        self.assertEqual(response.status_code, 200)
        names = [item["name"] for item in response.json()["menu_items"]]
        self.assertNotIn("Grilled Fish", names)

    def test_5_max_price_filtering(self):
        self.client.force_login(self.user)
        response = self.client.get(f"/api/menu/{self.restaurant1.id}/?max_price=200")
        self.assertEqual(response.status_code, 200)
        names = [item["name"] for item in response.json()["menu_items"]]
        self.assertEqual(set(names), {"Paneer Tikka", "Butter Naan"})

    def test_6_invalid_max_price_returns_400(self):
        self.client.force_login(self.user)
        response = self.client.get(f"/api/menu/{self.restaurant1.id}/?max_price=abc")
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

    def test_7_negative_max_price_returns_400(self):
        self.client.force_login(self.user)
        response = self.client.get(f"/api/menu/{self.restaurant1.id}/?max_price=-50")
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

    def test_8_non_existing_restaurant_returns_404(self):
        self.client.force_login(self.user)
        response = self.client.get("/api/menu/9999/")
        self.assertEqual(response.status_code, 404)
        self.assertIn("error", response.json())

    def test_9_post_request_returns_405(self):
        self.client.force_login(self.user)
        response = self.client.post(f"/api/menu/{self.restaurant1.id}/")
        self.assertEqual(response.status_code, 405)

    def test_10_empty_max_price_returns_400(self):
        self.client.force_login(self.user)
        response = self.client.get(f"/api/menu/{self.restaurant1.id}/?max_price=")
        self.assertEqual(response.status_code, 400)

    def test_11_nan_max_price_returns_400(self):
        self.client.force_login(self.user)
        response = self.client.get(f"/api/menu/{self.restaurant1.id}/?max_price=nan")
        self.assertEqual(response.status_code, 400)

    def test_12_inf_max_price_returns_400(self):
        self.client.force_login(self.user)
        response = self.client.get(f"/api/menu/{self.restaurant1.id}/?max_price=inf")
        self.assertEqual(response.status_code, 400)

    def test_13_zero_max_price_works(self):
        self.client.force_login(self.user)
        response = self.client.get(f"/api/menu/{self.restaurant1.id}/?max_price=0")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["menu_items"], [])
