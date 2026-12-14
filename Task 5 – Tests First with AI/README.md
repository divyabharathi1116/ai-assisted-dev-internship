Calculate the average of student marks in Python while using AI-assisted unit testing to catch edge cases and verify bug detection.

# Student Marks Average Calculator – AI-Assisted Unit Testing

## Objective
Create a simple Python function (`calculate_average(marks)`) to calculate the average of student marks, generate unit tests with AI assistance, review and expand those tests for missing edge cases, and prove that the tests fail when the function is intentionally broken.

## Project Description
This beginner-friendly project demonstrates a **tests-first** workflow using Python's built-in `unittest` module. It combines input validation in `main.py` with 15 automated unit tests in `test_main.py`, alongside documentation explaining how AI test suggestions were reviewed and verified.

## Features
- Calculates the arithmetic average for a valid list of student marks (`0` to `100`, integer or decimal).
- Rejects empty lists with `ValueError`.
- Rejects marks below `0` or above `100` with `ValueError`.
- Rejects non-numeric values (such as strings, `None`, or booleans) and non-list inputs with `ValueError`.
- Includes 15 automated unit tests (9 core AI-suggested cases + 6 additional edge cases) using `unittest`.
- Includes a step-by-step break-test guide (`BREAK_TEST_GUIDE.md`) to prove the tests catch calculation bugs.

## Folder Structure
```text
task-5-tests-first-with-ai/
    main.py
    test_main.py
    README.md
    AI_NOTES.md
    BREAK_TEST_GUIDE.md
    requirements.txt
    .gitignore
    output.png
```

## Python Requirements
- Python 3.x (verified with **Python 3.15.2**)
- No external packages required (uses Python's built-in `unittest` standard library module; see `requirements.txt`).

## How to Run the Program
From inside the `task-5-tests-first-with-ai` folder, run:

```powershell
py main.py
```

## How to Run Unit Tests
From inside the `task-5-tests-first-with-ai` folder, run:

```powershell
py -m unittest -v
```

## Test Cases and Expected Results

| # | Test Name | Input | Expected Result | Source |
|---|---|---|---|---|
| 1 | `test_normal_marks` | `[80, 90, 100]` | `90` | Initial AI test |
| 2 | `test_all_zero_marks` | `[0, 0, 0]` | `0` | Initial AI test |
| 3 | `test_all_hundred_marks` | `[100, 100, 100]` | `100` | Initial AI test |
| 4 | `test_single_mark` | `[75]` | `75` | Initial AI test |
| 5 | `test_decimal_marks` | `[80.5, 90.5]` | `85.5` | Initial AI test |
| 6 | `test_empty_list_raises_value_error` | `[]` | `ValueError` | Initial AI test |
| 7 | `test_negative_mark_raises_value_error` | `[80, -5, 90]` | `ValueError` | Initial AI test |
| 8 | `test_mark_above_hundred_raises_value_error` | `[80, 105, 90]` | `ValueError` | Initial AI test |
| 9 | `test_invalid_text_input_raises_value_error` | `["abc", 90]` | `ValueError` | Initial AI test |
| 10 | `test_non_list_text_input_raises_value_error` | `"90"` | `ValueError` | Added after review |
| 11 | `test_boolean_in_marks_raises_value_error` | `[True, 90]` | `ValueError` | Added after review |
| 12 | `test_boundary_invalid_decimals_raise_value_error` | `[-0.01, 50]`, `[50, 100.01]` | `ValueError` | Added after review |
| 13 | `test_mixed_valid_boundaries` | `[0, 100]` | `50` | Added after review |
| 14 | `test_invalid_element_at_end_raises_value_error` | `[80, 90, "invalid"]` | `ValueError` | Added after review |
| 15 | `test_repeating_decimal_average` | `[90, 95, 93]` | `~92.6666667` | Added after review |

## How Intentional Breaking Was Tested
Following `BREAK_TEST_GUIDE.md`:
1. Running `py -m unittest -v` on the correct function passed all 15 tests (`OK`).
2. Temporarily changing the return line in `main.py` to `(total / len(marks)) + 1` and re-running `py -m unittest -v` caused **7 calculation tests to fail** (`FAILED (failures=7)`), while the 8 `ValueError` validation tests continued to pass.
3. Restoring `return total / len(marks)` in `main.py` and re-running `py -m unittest -v` returned all 15 tests to `OK`.

## Screenshot
`output.png` is currently a placeholder image because a live GUI terminal screenshot was not captured automatically.

To replace `output.png` with your own real screenshot:
1. Open a terminal in `D:\INTERNSHIP\task-5-tests-first-with-ai`.
2. Run `py -m unittest -v`.
3. Capture the terminal window showing all 15 passing tests (for example, using Windows Snipping Tool: `Win + Shift + S`).
4. Save the screenshot as `output.png` inside `D:\INTERNSHIP\task-5-tests-first-with-ai`, overwriting the placeholder.

## What I Learned
- Writing and reviewing unit tests early helps catch subtle Python edge cases such as `bool` subclassing `int` (`True` and `False`) and non-list inputs.
- Testing an intentional bug ("break testing") proves that unit tests genuinely verify expected outputs instead of passing trivially.
- Separating valid calculation tests from `ValueError` validation tests makes it clear which part of the function failed.

## AI Tool Usage Disclosure
An AI coding assistant was used to scaffold `main.py`, generate the initial 9 unit tests in `test_main.py`, identify missing edge cases (6 additional tests), and draft the project documentation (`README.md`, `AI_NOTES.md`, and `BREAK_TEST_GUIDE.md`). Full details of the test review process are documented in `AI_NOTES.md`.
