"""Version A – Manual Student Grade Calculator (Starter Workspace).

Complete this implementation yourself WITHOUT AI assistance so that your
productivity measurement experiment stays honest and fair.

See ../requirements.md for the exact rules and return dictionary format.
"""


def calculate_student_grades(marks):
    """Validate marks and return {'total': float, 'average': float, 'grade': str}.

    TODO (Manual Implementation):
    1. Check that marks is a non-empty list (raise ValueError otherwise).
    2. Validate each item is a finite number (not bool) between 0 and 100.
    3. Compute total = round(sum(validated), 2).
    4. Compute average = round(total / len(validated), 2).
    5. Determine grade: A (>=90), B (>=75), C (>=60), D (>=50), else Fail.
    6. Return {"total": total, "average": average, "grade": grade}.
    """
    raise NotImplementedError(
        "Manual starter template: implement calculate_student_grades(marks) without AI assistance."
    )


if __name__ == "__main__":
    sample = [80, 90, 100]
    print(calculate_student_grades(sample))
