"""Student Grade Calculator.

A beginner-friendly command-line program that collects marks for five
subjects, validates each input, computes total and average marks, and
determines the final letter grade.
"""


def validate_mark(raw_value):
    """Convert raw input to a valid mark between 0 and 100.

    Args:
        raw_value (str | int | float): The mark value entered by the user.

    Returns:
        float: The validated numeric mark in the range 0 to 100.

    Raises:
        ValueError: If the value is non-numeric, boolean, NaN/infinite,
            below 0, or above 100.
    """
    if isinstance(raw_value, bool):
        raise ValueError("Mark must be a number between 0 and 100.")

    try:
        mark = float(raw_value)
    except (TypeError, ValueError) as exc:
        raise ValueError("Invalid input. Please enter a numeric value.") from exc

    # Reject NaN and infinite values since they are not valid marks.
    if mark != mark or mark == float("inf") or mark == float("-inf"):
        raise ValueError("Mark must be a finite number between 0 and 100.")

    if not (0 <= mark <= 100):
        raise ValueError("Invalid mark. Please enter a value between 0 and 100.")

    return mark


def get_subject_marks(subject_count=5):
    """Prompt the user until valid marks are collected for all subjects.

    Args:
        subject_count (int, optional): Number of subjects to collect.
            Defaults to 5.

    Returns:
        list[float]: A list of validated marks for each subject.

    Raises:
        ValueError: If subject_count is less than 1.
    """
    if not isinstance(subject_count, int) or isinstance(subject_count, bool) or subject_count < 1:
        raise ValueError("Subject count must be a positive integer.")

    marks = []
    for subject_number in range(1, subject_count + 1):
        while True:
            raw_input = input(f"Enter marks for subject {subject_number} (0-100): ").strip()
            try:
                mark = validate_mark(raw_input)
                marks.append(mark)
                break
            except ValueError as err:
                print(f"Error: {err}")

    return marks


def calculate_total(marks):
    """Calculate the sum of all marks in a non-empty list.

    Args:
        marks (list[int | float]): A non-empty list of numeric marks.

    Returns:
        float: The total sum of the marks.

    Raises:
        ValueError: If marks is empty or contains invalid mark values.
    """
    if not isinstance(marks, list) or len(marks) == 0:
        raise ValueError("Marks must be a non-empty list.")

    validated = [validate_mark(item) for item in marks]
    return sum(validated)


def calculate_average(marks):
    """Calculate the arithmetic mean of a non-empty list of marks.

    Args:
        marks (list[int | float]): A non-empty list of numeric marks.

    Returns:
        float: The average mark.

    Raises:
        ValueError: If marks is empty or contains invalid mark values.
    """
    total = calculate_total(marks)
    return total / len(marks)


def determine_grade(average):
    """Determine the letter grade from an average mark.

    Args:
        average (int | float): Average mark in the range 0 to 100.

    Returns:
        str: One of 'A', 'B', 'C', 'D', or 'Fail'.

    Raises:
        ValueError: If average is not a valid numeric value in 0..100.
    """
    valid_average = validate_mark(average)
    if valid_average >= 90:
        return "A"
    if valid_average >= 75:
        return "B"
    if valid_average >= 60:
        return "C"
    if valid_average >= 50:
        return "D"
    return "Fail"


def display_result(student_name, marks, total, average, grade):
    """Display the formatted student grade report.

    Args:
        student_name (str): Name of the student.
        marks (list[float]): List of validated subject marks.
        total (float): Total marks.
        average (float): Average marks.
        grade (str): Final grade letter or status.
    """
    print("\n--- Student Grade Report ---")
    print(f"Student Name: {student_name}")
    print(f"Marks: {marks}")
    print(f"Total Marks: {total:.2f} / {len(marks) * 100}")
    print(f"Average Marks: {average:.2f}")
    print(f"Grade: {grade}")


def main():
    """Run the interactive Student Grade Calculator CLI application."""
    print("=== Student Grade Calculator ===")

    while True:
        student_name = input("Enter student name: ").strip()
        if student_name:
            break
        print("Error: Student name cannot be empty.")

    marks = get_subject_marks(5)
    total = calculate_total(marks)
    average = calculate_average(marks)
    grade = determine_grade(average)
    display_result(student_name, marks, total, average, grade)


if __name__ == "__main__":
    main()
