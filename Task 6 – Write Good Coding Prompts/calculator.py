"""Basic Calculator - Generated and improved from a structured coding prompt.

Performs addition (+), subtraction (-), multiplication (*), and division (/).
Handles invalid numbers, unsupported operators, and division by zero safely.
"""


def get_number(prompt):
    """Repeatedly ask the user for a valid number until one is entered."""
    while True:
        user_input = input(prompt).strip()
        try:
            return float(user_input)
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def get_operator():
    """Repeatedly ask the user for a valid arithmetic operator."""
    valid_operators = ("+", "-", "*", "/")
    while True:
        operator = input("Choose an operation (+, -, *, /): ").strip()
        if operator in valid_operators:
            return operator
        print("Invalid operator. Please choose one of +, -, *, /.")


def calculate(num1, num2, operator):
    """Return the result of the arithmetic operation, or None on division by zero."""
    if operator == "+":
        return num1 + num2
    if operator == "-":
        return num1 - num2
    if operator == "*":
        return num1 * num2
    if operator == "/":
        if num2 == 0:
            return None
        return num1 / num2
    raise ValueError(f"Unsupported operator: {operator}")


def main():
    """Run the interactive calculator loop."""
    print("=== Simple Python Calculator ===")

    while True:
        num1 = get_number("Enter the first number: ")
        operator = get_operator()
        num2 = get_number("Enter the second number: ")

        result = calculate(num1, num2, operator)
        if result is None:
            print("Error: Division by zero is not allowed.")
        else:
            print(f"Result: {num1} {operator} {num2} = {result}")

        again = input("Do you want to calculate again? (yes/no): ").strip().lower()
        if again not in ("yes", "y"):
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
