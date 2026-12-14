"""Bug 1 Fix: Syntax Error (Missing Colon).

Original bug:
    if score >= 50
Fix:
    Added the missing ':' at the end of the if statement.
"""


def check_pass(score):
    """Return 'Pass' if score is 50 or higher, otherwise 'Fail'."""
    if score >= 50:
        return "Pass"
    return "Fail"


if __name__ == "__main__":
    student_score = 78
    print(f"Score: {student_score} -> Result: {check_pass(student_score)}")
    print(f"Score: 42 -> Result: {check_pass(42)}")
