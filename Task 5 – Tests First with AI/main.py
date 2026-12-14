"""Student Marks Average Calculator.

Provides a simple, beginner-friendly function to calculate the average
of student marks with input validation.
"""


def calculate_average(marks):
    """Calculate and return the average of a list of student marks.

    Args:
        marks (list): A non-empty list of numeric marks between 0 and 100.

    Returns:
        float: The arithmetic average of the marks.

    Raises:
        ValueError: If marks is not a list, is empty, contains non-numeric
            values (including booleans), or contains any mark below 0 or above 100.
    """
    # Ensure the input itself is a list so text or None is rejected cleanly.
    if not isinstance(marks, list):
        raise ValueError("Marks must be provided as a list.")

    # Reject an empty list because division by zero is not valid.
    if len(marks) == 0:
        raise ValueError("Marks list cannot be empty.")

    total = 0.0

    # Validate each mark before adding it to the running total.
    for mark in marks:
        # In Python, bool is a subclass of int (True == 1, False == 0),
        # so we explicitly reject booleans as non-numeric.
        if isinstance(mark, bool) or not isinstance(mark, (int, float)):
            raise ValueError("All marks must be numeric values.")

        # Reject marks outside the valid 0 to 100 range (also catches NaN/inf).
        if not (0 <= mark <= 100):
            raise ValueError("Each mark must be between 0 and 100.")

        total += mark

    # Calculate and return the average.
    return total / len(marks)


if __name__ == "__main__":
    sample_marks = [80, 90, 100]
    average = calculate_average(sample_marks)
    print("Student Marks Average Calculator")
    print(f"Sample Marks: {sample_marks}")
    print(f"Average Mark: {average}")
