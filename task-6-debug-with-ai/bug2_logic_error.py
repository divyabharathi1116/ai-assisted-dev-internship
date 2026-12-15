"""Bug 2 Fix: Logic Error (Operator Precedence in Average Calculation).

Original bug:
    return mark1 + mark2 + mark3 / 3
    Python evaluates '/' before '+', so only mark3 was divided by 3.
Fix:
    Added parentheses around the sum: (mark1 + mark2 + mark3) / 3.
"""


def calculate_average(mark1, mark2, mark3):
    """Return the arithmetic average of three marks."""
    return (mark1 + mark2 + mark3) / 3


if __name__ == "__main__":
    average = calculate_average(80, 90, 100)
    print(f"Marks: 80, 90, 100 -> Average: {average:.2f}")
