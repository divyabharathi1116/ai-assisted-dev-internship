# Debugging Report – Task 5: Debug with AI Properly

**Environment:** Python 3.15.2 on Windows  
**Repository:** `ai-assisted-dev-internship` (`main` branch)  
**Folder:** `task-5-debug-with-ai`

---

## Bug 1: Syntax Error – Missing Colon (`bug1_syntax_error.py`)

### Bug Description
The `if` statement inside `check_pass(score)` is missing a colon (`:`) at the end of the condition line. In Python, compound headers (`if`, `elif`, `else`, `for`, `while`, `def`) must end with a colon so Python knows a code block follows.

### Original Buggy Code
```python
def check_pass(score):
    if score >= 50
        return "Pass"
    return "Fail"


if __name__ == "__main__":
    student_score = 78
    print(f"Score: {student_score} -> Result: {check_pass(student_score)}")
```

### Error Message
Running `py bug1_syntax_error.py` before fixing produced:
```text
  File "D:\INTERNSHIP\ai-assisted-dev-internship\task-5-debug-with-ai\bug1_syntax_error.py", line 2
    if score >= 50
                  ^
SyntaxError: expected ':'
```

### Expected Output
```text
Score: 78 -> Result: Pass
Score: 42 -> Result: Fail
```

### AI-Generated Suggestion
Add a colon (`:`) at the end of `if score >= 50` so the line becomes `if score >= 50:`. Also test both a passing score (`78`) and a failing score (`42`) after fixing to verify both branches of the condition.

### Evaluation & Explanation of Why the Suggestion Is Correct
The suggestion is accurate and minimal. Python's parser raised `SyntaxError: expected ':'` on line 2 specifically because the `if` header lacked a terminating colon. Adding `:` resolves the syntax error without changing the intended condition (`>= 50`), and testing both `78` and `42` confirms both `"Pass"` and `"Fail"` return paths work.

### Final Fix / Corrected Code
```python
def check_pass(score):
    """Return 'Pass' if score is 50 or higher, otherwise 'Fail'."""
    if score >= 50:
        return "Pass"
    return "Fail"


if __name__ == "__main__":
    student_score = 78
    print(f"Score: {student_score} -> Result: {check_pass(student_score)}")
    print(f"Score: 42 -> Result: {check_pass(42)}")
```

### Actual Output After Fixing
```text
Score: 78 -> Result: Pass
Score: 42 -> Result: Fail
```

### Testing & Verification Results
- Command run: `py bug1_syntax_error.py`
- Exit code: `0`
- Result: Passed. Both the `"Pass"` (`78`) and `"Fail"` (`42`) branches executed cleanly with no syntax or runtime errors.

---

## Bug 2: Logic Error – Incorrect Operator Precedence (`bug2_logic_error.py`)

### Bug Description
`calculate_average(mark1, mark2, mark3)` was intended to compute the average of three marks, but omitted parentheses around `mark1 + mark2 + mark3`. Because division (`/`) has higher operator precedence than addition (`+`) in Python, only `mark3` was divided by `3`.

### Original Buggy Code
```python
def calculate_average(mark1, mark2, mark3):
    return mark1 + mark2 + mark3 / 3


if __name__ == "__main__":
    average = calculate_average(80, 90, 100)
    print(f"Marks: 80, 90, 100 -> Average: {average:.2f}")
```

### Error Message / Buggy Output
Python did not raise an exception or crash. Running `py bug2_logic_error.py` produced an incorrect result:
```text
Marks: 80, 90, 100 -> Average: 203.33
```
*(Because `80 + 90 + (100 / 3) = 170 + 33.3333... = 203.33`.)*

### Expected Output
```text
Marks: 80, 90, 100 -> Average: 90.00
```

### AI-Generated Suggestion
Wrap the three marks in parentheses so Python adds them together before dividing by `3`:
`return (mark1 + mark2 + mark3) / 3`

### Evaluation & Explanation of Why the Suggestion Is Correct
The suggestion correctly identifies operator precedence as the root cause. Logic errors do not throw Python tracebacks, so comparing the program's output (`203.33`) against a hand-calculated expected value (`(80 + 90 + 100) / 3 = 90.00`) is essential. Adding parentheses forces addition to happen before division.

### Final Fix / Corrected Code
```python
def calculate_average(mark1, mark2, mark3):
    """Return the arithmetic average of three marks."""
    return (mark1 + mark2 + mark3) / 3


if __name__ == "__main__":
    average = calculate_average(80, 90, 100)
    print(f"Marks: 80, 90, 100 -> Average: {average:.2f}")
```

### Actual Output After Fixing
```text
Marks: 80, 90, 100 -> Average: 90.00
```

### Testing & Verification Results
- Command run: `py bug2_logic_error.py`
- Exit code: `0`
- Result: Passed. Output matched the expected average of `90.00`.

---

## Bug 3: Runtime Error – Division by Zero (`bug3_runtime_error.py`)

### Bug Description
`calculate_class_average(marks)` calculates `sum(marks) / len(marks)` without checking whether `marks` is empty. When an empty list `[]` is passed, `len(marks)` is `0`, causing a `ZeroDivisionError` at runtime.

### Original Buggy Code
```python
def calculate_class_average(marks):
    return sum(marks) / len(marks)


if __name__ == "__main__":
    print("Class 1 average:", calculate_class_average([85, 90, 95]))
    print("Class 2 average:", calculate_class_average([]))
```

### Error Message
Running `py bug3_runtime_error.py` before fixing printed Class 1's average and then crashed on Class 2:
```text
Class 1 average: 90.0
Traceback (most recent call last):
  File "D:\INTERNSHIP\ai-assisted-dev-internship\task-5-debug-with-ai\bug3_runtime_error.py", line 7, in <module>
    print("Class 2 average:", calculate_class_average([]))
                              ~~~~~~~~~~~~~~~~~~~~~~~^^^^
  File "D:\INTERNSHIP\ai-assisted-dev-internship\task-5-debug-with-ai\bug3_runtime_error.py", line 2, in calculate_class_average
    return sum(marks) / len(marks)
           ~~~~~~~~~~~^~~~~~~~~~~~
ZeroDivisionError: division by zero
```

### Expected Output
```text
Class 1 average: 90.0
Class 2 average: No marks available (empty list handled safely).
```

### AI-Generated Suggestion
Add a guard condition (`if len(marks) == 0: return None`) inside `calculate_class_average(marks)` before dividing, and handle the `None` return value cleanly in the caller when printing the result.

### Evaluation & Explanation of Why the Suggestion Is Correct
Checking `len(marks) == 0` prevents division by zero before the `/` operator executes. Returning `None` (rather than `0`, which could be mistaken for a real `0.0` student average) is a clean, beginner-friendly signal that no marks were available, while keeping the program running without crashing.

### Final Fix / Corrected Code
```python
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
```

### Actual Output After Fixing
```text
Class 1 average: 90.0
Class 2 average: No marks available (empty list handled safely).
```

### Testing & Verification Results
- Command run: `py bug3_runtime_error.py`
- Exit code: `0`
- Result: Passed. Both `[85, 90, 95]` and `[]` ran cleanly without raising `ZeroDivisionError`.
