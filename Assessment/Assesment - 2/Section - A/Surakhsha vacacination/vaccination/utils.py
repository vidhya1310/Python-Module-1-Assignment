
from decimal import Decimal


def calculate_price(vaccine_type, qty, home_visit=False):

    if qty > 4:
        raise ValueError("At most 4 people per booking.")

    if qty < 1:
        raise ValueError("Quantity must be at least 1.")

    if vaccine_type == 'flu':
        total = Decimal(qty) * Decimal('900')

    elif vaccine_type == 'child':
        total = Decimal('1500') + (Decimal(qty - 1) * Decimal('1200'))

    elif vaccine_type == 'travel':
        total = Decimal(qty) * Decimal('2500')

        if qty >= 3:
            total = total * Decimal('0.90')

    else:
        raise ValueError("Invalid vaccine type.")

    if home_visit:
        total += Decimal('400')

    return total
