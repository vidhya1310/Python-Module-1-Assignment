items = [100, 200, 150, 300, 250, 120, 180, 500]

count = 0
subtotal = 0

for price in items:
    if price > 150:
        print("Price:", price)
        count += 1
        subtotal += price

print("Total items above Rs 150:", count)
print("Subtotal:", subtotal)