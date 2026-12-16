"""Version B – AI-Assisted Student Grade Calculator."""

import math


def _validate_single_mark(raw_value):
    """Validate one mark and return it as a finite float in 0..100."""
    if isinstance(raw_value, bool):
        raise ValueError("Boolean values are not valid marks.")

    try:
        mark = float(raw_value)
    except (TypeError, ValueError) as exc:
        raise ValueError("Marks must be numeric values.") from exc

    if not math.isfinite(mark) or mark < 0 or mark > 100:
        raise ValueError("Each mark must be a finite number between 0 and 100.")

    return mark


def _determine_grade(average):
    """Map numeric average to letter grade."""
    if average >= 90:
        return "A"
    if average >= 75:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    return "Fail"


def calculate_student_grades(marks):
    """Validate marks and return {'total', 'average', 'grade'}."""
    if not isinstance(marks, list) or len(marks) == 0:
        raise ValueError("Marks must be a non-empty list.")

    validated = [_validate_single_mark(item) for item in marks]
    total = round(sum(validated), 2)
    average = round(total / len(validated), 2)
    grade = _determine_grade(average)

    return {
        "total": total,
        "average": average,
        "grade": grade,
    }


if __name__ == "__main__":
    sample = [80, 90, 100]
    print("AI version result:", calculate_student_grades(sample))
