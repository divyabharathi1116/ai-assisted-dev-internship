# Refactoring Report – Task 8: Safe Code Refactoring

**Project:** Safe Code Refactoring (`expense_tracker.py`)  
**Repository:** `ai-assisted-dev-internship` (`task-8-refactor-safely/`)  
**Environment:** Python 3.15.2  
**Test Suite:** `tests/test_expense_tracker.py` (`unittest`)

---

## 1. Original Code Problems
The original 153-line `expense_tracker.py` worked, but had several readability and maintenance problems:
1. **Duplicated validation logic:** `add_expense()` repeated the exact same description, boolean, float, `NaN`/`inf`, and `<= 0` checks already written in `validate_expense()`. `main()` also repeated empty-description, `float()`, and `<= 0` checks.
2. **Duplicated summation loops:** `calculate_total()` summed amounts with a `while` loop, `calculate_average()` wrote a second `for` loop to compute the same sum, and `display_expenses()` wrote a third `for` loop to calculate the total again.
3. **Unclear variable names:** Single-letter and cryptic names (`lst`, `d`, `d2`, `a`, `t`, `v`, `s`, `c`, `r`, `mx`, `ch`, `run`) made the code harder to follow.
4. **Long `main()` loop:** Menu printing, input validation, and output formatting were all mixed into one long loop.
5. **Missing docstrings:** Functions had no brief documentation explaining parameters or return values.

---

## 2. Functions Created & Refactored
- `validate_expense(description, amount)` — Single source of truth for validating descriptions and positive finite amounts.
- `add_expense(expenses, description, amount)` — Calls `validate_expense()` and appends the cleaned dictionary entry.
- `calculate_total(expenses)` — Computes total using `sum(expense["amount"] for expense in expenses)`.
- `calculate_average(expenses)` — Returns `0.0` if empty; otherwise reuses `calculate_total(expenses) / len(expenses)`.
- `find_highest_expense(expenses)` — Returns `None` if empty; otherwise returns `max(expenses, key=lambda expense: expense["amount"])`.
- `display_expenses(expenses)` — Prints numbered items with `enumerate()` and reuses `calculate_total(expenses)`.
- `print_menu()` — Extracted helper that prints the 6-option menu cleanly.
- `main()` — Runs the interactive menu loop and catches `ValueError` from `add_expense()`.

---

## 3. Refactoring Improvements
1. **Stage 1 (Calculations & Display):** Removed duplicated summation loops in `calculate_average()` and `display_expenses()`, replaced `while` loops with `sum()`, `max()`, and `enumerate()`, renamed cryptic variables, and added docstrings.
2. **Stage 2 (Validation & Menu):** Simplified `validate_expense()` with `math.isfinite()`, made `add_expense()` call `validate_expense()` instead of duplicating validation, extracted `print_menu()`, and let `main()` delegate validation to `add_expense()`. Overall file size dropped from **153 lines** to **126 lines**.

---

## 4. Before-and-After Comparison

### Before (Original Messy Code)
```python
def calculate_average(lst):
    if len(lst) == 0:
        return 0.0
    # Messy: repeats the sum loop instead of calling calculate_total
    s = 0.0
    c = 0
    for x in lst:
        s = s + x["amount"]
        c = c + 1
    r = s / c
    return r
```

### After (Refactored Code)
```python
def calculate_average(expenses):
    """Return the average expense amount, or 0.0 if the list is empty."""
    if not expenses:
        return 0.0
    return calculate_total(expenses) / len(expenses)
```

---

## 5. Actual Test Results

| Stage | Command Run | Result |
|---|---|---|
| Original messy code (before refactoring) | `py -m unittest discover -s task-8-refactor-safely\tests -v` | `Ran 9 tests in 0.001s` — `OK` |
| After Stage 1 (calculation refactor) | `py -m unittest discover -s task-8-refactor-safely\tests -v` | `Ran 9 tests in 0.001s` — `OK` |
| After Stage 2 (validation & menu refactor) | `py -m unittest discover -s task-8-refactor-safely\tests -v` | `Ran 9 tests in 0.001s` — `OK` |
| Interactive CLI test (empty list, `-15`, `abc`, `"   "`, valid entries, exit) | `py task-8-refactor-safely\expense_tracker.py` | Clean execution (exit code `0`) |

---

## 6. What I Learned
- Writing `unittest` tests *before* refactoring creates a reliable safety net that catches accidental regressions immediately.
- Refactoring in small, verified steps (calculations first, then validation and menu) keeps changes safe and easy to review.
- Eliminating duplicated logic and using clear names makes Python code simpler for beginners to read and maintain.
