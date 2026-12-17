from decimal import Decimal


def calculate_amount(slot_type, qty, home):
    """
    Type 1: Rs. 900 per person.
    Type 2: Rs. 1,500 for the first person and Rs. 1,200 for each
            additional person.
    Type 3: Rs. 2,500 per person; 10% discount for 3 or more people.
    Home visit: additional Rs. 400 per booking.
    """
    qty = int(qty)
    if slot_type == 1:
        total = Decimal("900.00") * qty
    elif slot_type == 2:
        total = Decimal("1500.00") + Decimal("1200.00") * (qty - 1)
    elif slot_type == 3:
        total = Decimal("2500.00") * qty
        if qty >= 3:
            total *= Decimal("0.90")
    else:
        raise ValueError("Invalid slot type.")

    if home:
        total += Decimal("400.00")
    return total.quantize(Decimal("0.01"))
