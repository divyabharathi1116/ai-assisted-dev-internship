# Original Python Code – Student Grade Calculator

Source file: `python_version.py`

## Purpose
`python_version.py` is the reference implementation used before converting the calculator into JavaScript (`javascript_version.js`).

## Core Functions
1. `validate_mark(value)` — Rejects booleans (`isinstance(value, bool)`), blank strings (`value.strip() == ""`), non-numeric strings (`ValueError`), `NaN`/`inf` (`math.isfinite`), and marks outside `0` to `100`.
2. `determine_grade(average)` — Maps numeric averages (`>= 90` `A`, `>= 75` `B`, `>= 60` `C`, `>= 50` `D`, otherwise `Fail`).
3. `calculate_grade_report(marks)` — Validates non-empty `list`, sums validated marks, rounds total and average with `round(..., 2)`, and returns `{"total", "average", "grade"}`.
