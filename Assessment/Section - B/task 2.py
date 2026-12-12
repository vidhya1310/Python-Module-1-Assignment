
# Restaurant Menu Organiser

import random

# Store menu using nested dictionary
menu = {
    "Pizza": {"price": 250, "category": "Main"},
    "Burger": {"price": 120, "category": "Main"},
    "Sandwich": {"price": 100, "category": "Starter"},
    "Pasta": {"price": 180, "category": "Main"},
    "Ice Cream": {"price": 80, "category": "Dessert"},
    "Brownie": {"price": 150, "category": "Dessert"},
    "French Fries": {"price": 90, "category": "Starter"}
}

# Display restaurant menu
print("========== RESTAURANT MENU ==========")

for item, details in menu.items():
    print(item, "- Rs.", details["price"],
          "- Category:", details["category"])

# Take budget from user
budget = int(input("\nEnter your budget: Rs. "))

# Filter items using list comprehension
budget_picks = [
    item for item, details in menu.items()
    if details["price"] < budget
]

# Display budget picks
print("\n========== BUDGET PICKS ==========")

if budget_picks:
    for item in budget_picks:
        print(item, "- Rs.", menu[item]["price"])
else:
    print("No items available within your budget.")

# Suggest random food item
chef_pick = random.choice(list(menu.keys()))

print("\n========== CHEF'S PICK OF THE DAY ==========")
print("Today's Special:", chef_pick)
print("Price: Rs.", menu[chef_pick]["price"])
print("Category:", menu[chef_pick]["category"])

# Group items by category
categories = {}

for item, details in menu.items():
    category = details["category"]

    if category not in categories:
        categories[category] = []

    categories[category].append(
        (item, details["price"])
    )

# Display category-wise menu and average price
print("\n========== CATEGORY-WISE MENU ==========")

for category, items in categories.items():

    total_price = 0

    print("\nCategory:", category)

    for item, price in items:
        print(item, "- Rs.", price)
        total_price += price

    average_price = total_price / len(items)

    print("Average Price: Rs.", round(average_price, 2))

print("\nThank you!")
