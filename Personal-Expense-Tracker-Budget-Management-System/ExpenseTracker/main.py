
from expense import ExpenseManager
from calculations import calculate_discount, calculate_tax
from reports import display_expense_report, display_adjusted_expenses


def get_positive_amount(prompt):

    while True:
        try:
            amount = float(input(prompt))

            if amount <= 0:
                print("Error: Please enter an amount greater than zero.")
                continue

            return amount

        except ValueError:
            print("Invalid input. Please enter a valid number.")


def display_menu():

    print("\n" + "=" * 45)
    print("       PERSONAL EXPENSE TRACKER")
    print("=" * 45)
    print("1. Set Monthly Budget")
    print("2. Add New Expense")
    print("3. View Expense Report")
    print("4. Apply 10% Discount")
    print("5. Calculate 5% Tax")
    print("6. Exit")
    print("=" * 45)


def main():

    manager = ExpenseManager()

    print("\nWelcome to Personal Expense Tracker!")
    print("Manage your monthly budget and expenses easily.")

    while True:
        display_menu()

        choice = input("Enter your choice (1-6): ").strip()

        try:

            if choice == "1":
                budget = get_positive_amount(
                    "Enter your monthly budget (Rs.): "
                )

                manager.set_budget(budget)

                print(
                    f"\nMonthly budget successfully set to "
                    f"Rs. {budget:.2f}"
                )

            elif choice == "2":

                print("\n--- ADD NEW EXPENSE ---")

                name = input("Enter expense name: ").strip()

                amount = get_positive_amount(
                    "Enter expense amount (Rs.): "
                )

                category = input(
                    "Enter expense category: "
                ).strip()

                expense = manager.add_expense(
                    name, amount, category
                )

                print("\nExpense successfully recorded!")
                print(f"Expense Name : {expense.name}")
                print(f"Category     : {expense.category}")
                print(f"Amount       : Rs. {expense.amount:.2f}")

                if manager.monthly_budget > 0:
                    remaining = manager.get_remaining_budget()

                    if remaining < 0:
                        print(
                            "\nWARNING: You have exceeded "
                            "your monthly budget!"
                        )
                        print(
                            f"Exceeded Amount: Rs. "
                            f"{abs(remaining):.2f}"
                        )

                    else:
                        print(
                            f"Remaining Budget: Rs."
                            f"{remaining:.2f}"
                        )
                else:
                    print(
                        "\nNote: Set a monthly budget to "
                        "monitor your spending."
                    )

            elif choice == "3":

                display_expense_report(
                    manager.get_expenses(),
                    manager.monthly_budget
                )

            elif choice == "4":

                display_adjusted_expenses(
                    manager.get_expenses(),
                    "Discount",
                    calculate_discount
                )

            elif choice == "5":

                display_adjusted_expenses(
                    manager.get_expenses(),
                    "Tax",
                    calculate_tax
                )

            elif choice == "6":

                print("\nThank you for using Expense Tracker!")
                print("Your session has been completed.")
                break

            else:
                print(
                    "\nInvalid choice. Please select "
                    "a number between 1 and 6."
                )

        except ValueError as error:
            print(f"\nError: {error}")

        except Exception as error:
            print(f"\nAn unexpected error occurred: {error}")


if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user.")
        print("Thank you for using Expense Tracker.")
