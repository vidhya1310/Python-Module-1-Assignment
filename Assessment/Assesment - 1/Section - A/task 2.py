# Nested dictionary of restaurant sales data

sales = {
    "Mumbai Restaurant": {
        "Pizza": 50,
        "Burger": 40,
        "Pasta": 30
    },

    "Ahmedabad Restaurant": {
        "Dhokla": 60,
        "Khaman": 45
    },

    "Mumbai Food Court": {
        "Sandwich": 25,
        "Biryani": 35
    }
}

# List comprehension to get all dishes from Mumbai restaurants

dishes = [
    dish
    for restaurant, menu in sales.items()
    if "Mumbai" in restaurant
    for dish in menu
]

# Display result
print("Mumbai Dishes:", dishes)

# Pass the list directly into another function
print("Total Dishes:", len(dishes))