"""Simple Expense Tracker - Clean, refactored version."""

import math


def validate_expense(description, amount):
    """Validate an expense description and positive numeric amount."""
    if not isinstance(description, str):
        raise ValueError("Invalid description.")

    cleaned_description = description.strip()
    if not cleaned_description:
        raise ValueError("Description cannot be empty.")

    if isinstance(amount, bool):
        raise ValueError("Amount must be a number.")

    try:
        numeric_amount = float(amount)
    except (TypeError, ValueError) as exc:
        raise ValueError("Invalid input. Please enter a numeric amount.") from exc

    if not math.isfinite(numeric_amount):
        raise ValueError("Amount must be a finite number.")

    if numeric_amount <= 0:
        raise ValueError("Expense must be greater than zero.")

    return cleaned_description, numeric_amount


def add_expense(expenses, description, amount):
    """Validate and append an expense entry to the expenses list."""
    cleaned_description, numeric_amount = validate_expense(description, amount)
    expenses.append({"description": cleaned_description, "amount": numeric_amount})
    return expenses


def calculate_total(expenses):
    """Return the sum of all expense amounts."""
    return sum(expense["amount"] for expense in expenses)


def calculate_average(expenses):
    """Return the average expense amount, or 0.0 if the list is empty."""
    if not expenses:
        return 0.0
    return calculate_total(expenses) / len(expenses)


def find_highest_expense(expenses):
    """Return the expense dictionary with the highest amount, or None if empty."""
    if not expenses:
        return None
    return max(expenses, key=lambda expense: expense["amount"])


def display_expenses(expenses):
    """Print every recorded expense and the total summary."""
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\n--- All Expenses ---")
    for index, expense in enumerate(expenses, start=1):
        print(f"{index}. {expense['description']} - ${expense['amount']:.2f}")

    total = calculate_total(expenses)
    print(f"Total items: {len(expenses)}, Total amount: ${total:.2f}")


def print_menu():
    """Display the main expense tracker menu."""
    print("\n=== Expense Tracker Menu ===")
    print("1. Add an expense")
    print("2. Display all expenses")
    print("3. Calculate total expenses")
    print("4. Calculate average expenses")
    print("5. Find highest expense")
    print("6. Exit")


def main():
    """Run the interactive expense tracker application."""
    expenses = []

    while True:
        print_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            description = input("Enter expense description: ")
            raw_amount = input("Enter expense amount: ")
            try:
                add_expense(expenses, description, raw_amount)
                added = expenses[-1]
                print(f"Added: {added['description']} (${added['amount']:.2f})")
            except ValueError as err:
                print(f"Error: {err}")
        elif choice == "2":
            display_expenses(expenses)
        elif choice == "3":
            if not expenses:
                print("No expenses recorded yet.")
            else:
                print(f"Total Expenses: ${calculate_total(expenses):.2f}")
        elif choice == "4":
            if not expenses:
                print("No expenses recorded yet.")
            else:
                print(f"Average Expense: ${calculate_average(expenses):.2f}")
        elif choice == "5":
            highest = find_highest_expense(expenses)
            if highest is None:
                print("No expenses recorded yet.")
            else:
                print(f"Highest Expense: {highest['description']} (${highest['amount']:.2f})")
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1 to 6.")


if __name__ == "__main__":
    main()
