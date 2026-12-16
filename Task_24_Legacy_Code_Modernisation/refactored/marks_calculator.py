"""Modernised and refactored Student Marks Calculator."""

from collections.abc import Sequence
import math
from typing import TypedDict


class MarkReport(TypedDict):
    """Structured result dictionary matching legacy output."""

    total: float
    average: float
    grade: str
    status: str


def validate_mark(raw_value: int | float | str) -> float:
    """Validate and convert a single mark into a finite float between 0 and 100."""
    if isinstance(raw_value, bool):
        raise ValueError("Boolean not allowed")

    try:
        numeric_mark = float(raw_value)
    except (TypeError, ValueError) as exc:
        raise ValueError("Not a number") from exc

    if not math.isfinite(numeric_mark) or numeric_mark < 0 or numeric_mark > 100:
        raise ValueError("Out of range")

    return numeric_mark


def validate_marks_list(marks: Sequence[int | float | str]) -> list[float]:
    """Validate that marks is a non-empty list of valid 0..100 numbers."""
    if not isinstance(marks, list) or len(marks) == 0:
        raise ValueError("Bad marks list")

    return [validate_mark(item) for item in marks]


def calculate_total(marks: list[float]) -> float:
    """Return the rounded sum of validated marks."""
    return round(sum(marks), 2)


def calculate_average(marks: list[float]) -> float:
    """Return the rounded average mark reusing sum(marks)."""
    return round(sum(marks) / len(marks), 2)


def determine_grade(average: float) -> str:
    """Map average mark to letter grade using the fixed grading rule."""
    if average >= 90:
        return "A"
    if average >= 75:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    return "Fail"


def determine_status(average: float) -> str:
    """Return 'Pass' for average >= 50, otherwise 'Fail'."""
    return "Pass" if average >= 50 else "Fail"


def process_marks(marks: Sequence[int | float | str]) -> MarkReport:
    """Validate marks and compute total, average, grade, and pass/fail status."""
    validated_marks = validate_marks_list(marks)
    total = calculate_total(validated_marks)
    average = calculate_average(validated_marks)

    return {
        "total": total,
        "average": average,
        "grade": determine_grade(average),
        "status": determine_status(average),
    }


if __name__ == "__main__":
    sample = [75, 80, 85]
    print("Modernised result:", process_marks(sample))
