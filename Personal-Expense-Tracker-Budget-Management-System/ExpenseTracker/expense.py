
from datetime import datetime


class Expense:

    def __init__(self, name, amount, category):
        self.name = name
        self.amount = amount
        self.category = category
        self.date = datetime.now().strftime("%d-%m-%Y")


class ExpenseManager:

    def __init__(self):
        self.expenses = []
        self.monthly_budget = 0.0

    def set_budget(self, amount):
        if amount <= 0:
            raise ValueError("Budget must be greater than zero.")

        self.monthly_budget = amount

    def add_expense(self, name, amount, category):
        if not name.strip():
            raise ValueError("Expense name cannot be empty.")

        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        if not category.strip():
            raise ValueError("Category cannot be empty.")

        expense = Expense(
            name.strip().title(),
            amount,
            category.strip().title()
        )

        self.expenses.append(expense)
        return expense

    def get_expenses(self):
        return self.expenses

    def get_total_expenses(self):
        return sum(item.amount for item in self.expenses)

    def get_remaining_budget(self):
        return self.monthly_budget - self.get_total_expenses()

    def get_expense_count(self):
        return len(self.expenses)
