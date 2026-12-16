
from datetime import datetime

from calculations import calculate_average, calculate_category_totals


def display_expense_report(expenses, budget):

    print("\n" + "=" * 70)
    print("                  PERSONAL EXPENSE REPORT")
    print("=" * 70)

    report_date = datetime.now().strftime("%d-%m-%Y %I:%M %p")

    print(f"Report Date: {report_date}")
    print("-" * 70)

    if not expenses:
        print("No expenses have been recorded yet.")
        print("=" * 70)
        return

    total = sum(expense.amount for expense in expenses)
    count = len(expenses)

    average = calculate_average(total, count)
    remaining = budget - total

    print(
        f"{'No.':<5}"
        f"{'Expense Name':<20}"
        f"{'Category':<15}"
        f"{'Amount (Rs.)':>18}"
    )

    print("-" * 70)

    for index, expense in enumerate(expenses, start=1):
        print(
            f"{index:<5}"
            f"{expense.name:<20}"
            f"{expense.category:<15}"
            f"{expense.amount:>18.2f}"
        )

    print("-" * 70)

    print(f"Total Expenses    : Rs. {total:.2f}")
    print(f"Average Expense   : Rs. {average:.2f}")
    print(f"Monthly Budget    : Rs. {budget:.2f}")
    print(f"Remaining Budget  : Rs. {remaining:.2f}")

    print("\nCATEGORY-WISE EXPENSE SUMMARY")
    print("-" * 70)

    category_totals = calculate_category_totals(expenses)

    for category, amount in category_totals.items():
        print(f"{category:<30} : Rs. {amount:.2f}")

    print("-" * 70)

    if budget <= 0:
        print("Budget Status: Budget not configured.")

    elif remaining < 0:
        print(
            f"WARNING: Budget exceeded by "
            f"Rs. {abs(remaining):.2f}"
        )

    elif remaining == 0:
        print("Budget Status: Monthly budget fully utilized.")

    else:
        print("Budget Status: Within monthly budget.")

    print("=" * 70)


def display_adjusted_expenses(expenses,adjustment_type,calculation_function):

    if not expenses:
        print("\nNo expenses available for calculation.")
        return

    print("\n" + "=" * 70)
    print(f"{adjustment_type.upper()} SUMMARY")
    print("=" * 70)

    original_total = 0.0
    adjusted_total = 0.0

    print(
        f"{'Expense':<20}"
        f"{'Original (Rs.)':>20}"
        f"{'Adjusted (Rs.)':>20}"
    )

    print("-" * 70)

    for expense in expenses:

        adjusted_amount = calculation_function(expense.amount)

        original_total += expense.amount
        adjusted_total += adjusted_amount

        print(
            f"{expense.name:<20}"
            f"{expense.amount:>20.2f}"
            f"{adjusted_amount:>20.2f}"
        )

    print("-" * 70)

    print(f"Original Total : Rs. {original_total:.2f}")
    print(f"Adjusted Total : Rs. {adjusted_total:.2f}")

    difference = abs(adjusted_total - original_total)

    if adjustment_type.lower() == "discount":
        print(f"Total Savings  : Rs. {difference:.2f}")
    else:
        print(f"Total Tax      : Rs. {difference:.2f}")

    print("=" * 70)
