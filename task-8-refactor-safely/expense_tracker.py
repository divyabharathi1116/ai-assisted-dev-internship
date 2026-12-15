# Original messy expense tracker (before refactoring)


def validate_expense(d, a):
    if not isinstance(d, str):
        raise ValueError("Invalid description")
    d2 = d.strip()
    if d2 == "":
        raise ValueError("Empty description")
    if isinstance(a, bool):
        raise ValueError("Invalid amount")
    try:
        v = float(a)
    except (TypeError, ValueError):
        raise ValueError("Amount must be a number")
    if v != v or v == float("inf") or v == float("-inf"):
        raise ValueError("Invalid number")
    if v <= 0:
        raise ValueError("Expense must be greater than zero")
    return d2, v


def add_expense(lst, d, a):
    # Messy: duplicates validation logic instead of reusing validate_expense
    if not isinstance(d, str):
        raise ValueError("Invalid description")
    t = d.strip()
    if t == "":
        raise ValueError("Empty description")
    if isinstance(a, bool):
        raise ValueError("Invalid amount")
    try:
        x = float(a)
    except (TypeError, ValueError):
        raise ValueError("Amount must be a number")
    if x != x or x == float("inf") or x == float("-inf"):
        raise ValueError("Invalid number")
    if x <= 0:
        raise ValueError("Expense must be greater than zero")
    item = {"description": t, "amount": x}
    lst.append(item)
    return lst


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


def main():
    lst = []
    run = True
    while run:
        print("\n=== Expense Tracker Menu ===")
        print("1. Add an expense")
        print("2. Display all expenses")
        print("3. Calculate total expenses")
        print("4. Calculate average expenses")
        print("5. Find highest expense")
        print("6. Exit")
        ch = input("Choose an option (1-6): ").strip()
        if ch == "1":
            d = input("Enter expense description: ").strip()
            if d == "":
                print("Error: Description cannot be empty.")
                continue
            raw = input("Enter expense amount: ").strip()
            try:
                v = float(raw)
                if v <= 0:
                    print("Error: Expense must be greater than zero.")
                    continue
            except ValueError:
                print("Error: Invalid input. Please enter a numeric amount.")
                continue
            try:
                add_expense(lst, d, v)
                print("Added: " + d + " ($" + format(v, ".2f") + ")")
            except ValueError as err:
                print("Error: " + str(err))
        elif ch == "2":
            display_expenses(lst)
        elif ch == "3":
            if len(lst) == 0:
                print("No expenses recorded yet.")
            else:
                t = calculate_total(lst)
                print("Total Expenses: $" + format(t, ".2f"))
        elif ch == "4":
            if len(lst) == 0:
                print("No expenses recorded yet.")
            else:
                av = calculate_average(lst)
                print("Average Expense: $" + format(av, ".2f"))
        elif ch == "5":
            if len(lst) == 0:
                print("No expenses recorded yet.")
            else:
                mx = find_highest_expense(lst)
                print("Highest Expense: " + mx["description"] + " ($" + format(mx["amount"], ".2f") + ")")
        elif ch == "6":
            print("Goodbye!")
            run = False
        else:
            print("Invalid option. Please choose 1 to 6.")


if __name__ == "__main__":
    main()
