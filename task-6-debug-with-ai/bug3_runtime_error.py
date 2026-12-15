"""Bug 3 Fix: Runtime Error (ZeroDivisionError on Empty List).

Original bug:
    return sum(marks) / len(marks)
    Passing [] caused len(marks) to be 0, raising ZeroDivisionError.
Fix:
    Check if the list is empty before dividing and handle it safely.
"""


def calculate_class_average(marks):
    """Return the average of marks, or None if the list is empty."""
    if len(marks) == 0:
        return None
    return sum(marks) / len(marks)


if __name__ == "__main__":
    class_1 = calculate_class_average([85, 90, 95])
    print("Class 1 average:", class_1)

    class_2 = calculate_class_average([])
    if class_2 is None:
        print("Class 2 average: No marks available (empty list handled safely).")
    else:
        print("Class 2 average:", class_2)
