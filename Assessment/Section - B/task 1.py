
# Order Cart Calculator

# Store menu items using a list of tuples
menu = [
    ("Pizza", 250),
    ("Burger", 120),
    ("Sandwich", 100),
    ("Pasta", 180),
    ("French Fries", 80),
    ("Cold Coffee", 90)
]

# Create an empty cart list
cart = []

# Display menu
print("========== FOOD MENU ==========")

for i, item in enumerate(menu, start=1):
    print(f"{i}. {item[0]} - Rs. {item[1]}")

print("\nEnter item numbers to add items.")
print("Type 'done' to finish your order.")

# Take user input
while True:
    choice = input("\nEnter item number: ")

    if choice.lower() == "done":
        break

    if choice.isdigit():
        choice = int(choice)

        if 1 <= choice <= len(menu):
            cart.append(menu[choice - 1])
            print(menu[choice - 1][0], "added to cart.")
        else:
            print("Invalid item number!")

    else:
        print("Please enter a valid number or done.")

# Function to calculate total
def calculate_total(cart):
    total = 0

    for item in cart:
        total += item[1]

    return total

# Calculate base total
base_total = calculate_total(cart)

# Calculate GST
if base_total > 600:
    gst_rate = 18
elif base_total > 300:
    gst_rate = 5
else:
    gst_rate = 0

gst_amount = base_total * gst_rate / 100

# Calculate final amount
final_amount = base_total + gst_amount

# Display order summary
print("\n========== ORDER SUMMARY ==========")

if len(cart) == 0:
    print("No items selected.")
else:
    for item in cart:
        print(f"{item[0]:<20} Rs. {item[1]}")

    print("-----------------------------------")
    print(f"Base Total       : Rs. {base_total}")
    print(f"GST Rate         : {gst_rate}%")
    print(f"GST Amount       : Rs. {gst_amount:.2f}")
    print("-----------------------------------")
    print(f"Final Payable    : Rs. {final_amount:.2f}")

print("Thank you for ordering!")
