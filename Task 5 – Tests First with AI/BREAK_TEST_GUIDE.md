# Break Test Guide – Proving the Tests Catch Bugs

A good unit test suite must fail when the code produces the wrong answer. This guide explains how to intentionally break `calculate_average(marks)` in `main.py`, verify that `test_main.py` catches the bug, and restore the working code.

## Step 1: Run Tests on the Correct Function
Run the unit tests while `main.py` is correct:

```powershell
py -m unittest -v
```

**What this means:** All 15 tests should pass (`OK`), confirming the baseline code works as expected.

## Step 2: Intentionally Break the Average Calculation
Open `main.py` and find the return line inside `calculate_average(marks)`:

```python
    # Calculate and return the average.
    return total / len(marks)
```

Temporarily change it to add `1` to the calculated average:

```python
    # Intentionally broken for testing:
    return (total / len(marks)) + 1
```

## Step 3: Run the Unit Tests Again
Run the test suite with the broken code in place:

```powershell
py -m unittest -v
```

## Step 4: Observe the Failures
With `+ 1` added to the average:
- **7 calculation tests fail** (`test_normal_marks`, `test_all_zero_marks`, `test_all_hundred_marks`, `test_single_mark`, `test_decimal_marks`, `test_mixed_valid_boundaries`, and `test_repeating_decimal_average`) because each returns `expected + 1` instead of the true average (for example, `91.0 != 90`).
- **8 validation tests still pass** because invalid inputs raise `ValueError` before reaching the broken `return` line.
- The final summary reports `FAILED (failures=7)`.

**What this means:** The tests are genuinely checking the math returned by `calculate_average(marks)` and are not passing by accident.

## Step 5: Restore the Original Correct Function
Change the return statement in `main.py` back to the correct version:

```python
    # Calculate and return the average.
    return total / len(marks)
```

## Step 6: Run the Unit Tests One Final Time
Verify that everything passes again after restoring the code:

```powershell
py -m unittest -v
```

**What this means:** All 15 tests pass (`Ran 15 tests ... OK`), confirming `main.py` has been restored cleanly and is not left broken.
