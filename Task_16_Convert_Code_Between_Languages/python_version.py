"""Student Grade Calculator - Original Python Implementation."""

import math


def validate_mark(value):
    """Validate a single mark and return it as a float in the range 0 to 100."""
    if isinstance(value, bool):
        raise ValueError("Mark must be a number between 0 and 100.")

    if isinstance(value, str) and value.strip() == "":
        raise ValueError("Mark cannot be empty.")

    try:
        mark = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError("Invalid input: mark must be numeric.") from exc

    if not math.isfinite(mark):
        raise ValueError("Mark must be a finite number.")

    if mark < 0 or mark > 100:
        raise ValueError("Mark must be between 0 and 100.")

    return mark


def determine_grade(average):
    """Return letter grade ('A', 'B', 'C', 'D', or 'Fail') from average mark."""
    if average >= 90:
        return "A"
    if average >= 75:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    return "Fail"


def calculate_grade_report(marks):
    """Validate marks list and return total, average, and grade."""
    if not isinstance(marks, list) or len(marks) == 0:
        raise ValueError("Marks list cannot be empty.")

    validated = [validate_mark(item) for item in marks]
    total = round(sum(validated), 2)
    average = round(total / len(validated), 2)
    grade = determine_grade(average)

    return {
        "total": total,
        "average": average,
        "grade": grade,
    }


def main():
    """Run a sample calculation when executed directly."""
    sample_marks = [85, 90, 95]
    report = calculate_grade_report(sample_marks)
    print("Student Grade Calculator (Python)")
    print(f"Marks: {sample_marks}")
    print(f"Total: {report['total']}")
    print(f"Average: {report['average']}")
    print(f"Grade: {report['grade']}")


if __name__ == "__main__":
    main()
