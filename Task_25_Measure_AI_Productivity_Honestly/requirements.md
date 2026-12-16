# Shared Requirements – Student Grade Calculator Experiment

Both `manual_version/grade_calculator.py` and `ai_version/grade_calculator.py` must implement the exact same specification:

## Required Function Signature
```python
calculate_student_grades(marks) -> dict
```

## Functional Rules
1. Accept a Python `list` of marks (`0` to `100`, integer or decimal).
2. Validate all inputs:
   - Reject non-list values and empty lists (`[]`) with `ValueError`.
   - Reject booleans (`True`, `False`), `None`, non-numeric strings (`"abc"`), `NaN`, and `inf` with `ValueError`.
   - Reject marks `< 0` or `> 100` with `ValueError`.
3. Calculate `total = round(sum(validated), 2)`.
4. Calculate `average = round(total / len(validated), 2)`.
5. Assign `grade` using the average:
   - `>= 90` → `"A"`
   - `>= 75` → `"B"`
   - `>= 60` → `"C"`
   - `>= 50` → `"D"`
   - `< 50` → `"Fail"`
6. Return `{"total": total, "average": average, "grade": grade}`.
