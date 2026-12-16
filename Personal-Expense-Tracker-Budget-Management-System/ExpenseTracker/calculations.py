
from decimal import Decimal, ROUND_HALF_UP


def calculate_average(total, count):

    if count == 0:
        return 0.0

    return total / count


def calculate_discount(amount, discount_rate=10):

    discount = amount * (discount_rate / 100)

    return round(amount - discount, 2)


def calculate_tax(amount, tax_rate=5):

    tax = amount * (tax_rate / 100)

    return round(amount + tax, 2)


def calculate_category_totals(expenses):

    category_totals = {}

    for expense in expenses:
        category = expense.category

        category_totals[category] = (
            category_totals.get(category, 0) + expense.amount
        )

    return category_totals
