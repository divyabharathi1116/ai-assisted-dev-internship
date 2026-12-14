# AI Usage Notes – Unit Testing Review

## 1. How AI Generated the Initial Unit Tests
To test `calculate_average(marks)` in `main.py`, an AI coding assistant was used to create an initial `unittest` suite in `test_main.py` before relying on the code. The prompt asked for tests covering normal inputs, boundary values, decimal marks, and invalid inputs that should raise `ValueError`.

## 2. Tests Initially Suggested by AI
The initial AI-generated test set covered these 9 core cases:
1. `test_normal_marks` — `[80, 90, 100]` expects `90`
2. `test_all_zero_marks` — `[0, 0, 0]` expects `0`
3. `test_all_hundred_marks` — `[100, 100, 100]` expects `100`
4. `test_single_mark` — `[75]` expects `75`
5. `test_decimal_marks` — `[80.5, 90.5]` expects `85.5`
6. `test_empty_list_raises_value_error` — `[]` expects `ValueError`
7. `test_negative_mark_raises_value_error` — `[80, -5, 90]` expects `ValueError`
8. `test_mark_above_hundred_raises_value_error` — `[80, 105, 90]` expects `ValueError`
9. `test_invalid_text_input_raises_value_error` — `["abc", 90]` expects `ValueError`

## 3. Missing Edge Cases Found During Review
After reviewing the initial 9 tests against `calculate_average(marks)`, several edge cases were missing:
- **Plain text or non-list passed directly:** Calling `calculate_average("90")` instead of passing a list.
- **Boolean values inside the list:** In Python, `bool` is a subclass of `int` (`True == 1`, `False == 0`), so `[True, 90]` would silently pass a naive `isinstance(mark, (int, float))` check unless explicitly blocked.
- **Decimal boundary values just outside 0–100:** Values such as `-0.01` and `100.01` should still be rejected.
- **Mixed boundary marks:** Combining `0` and `100` (`[0, 100]`) to check mixed extremes.
- **Invalid item at the end of a list:** Checking `[80, 90, "invalid"]` confirms the loop validates every item, not just the first item.
- **Repeating decimals:** Checking `[90, 95, 93]` with `assertAlmostEqual` verifies floating-point averages like `92.6666667`.

## 4. Additional Tests Added
To cover those gaps, 6 extra tests were added to `test_main.py`:
10. `test_non_list_text_input_raises_value_error` — `"90"` raises `ValueError`
11. `test_boolean_in_marks_raises_value_error` — `[True, 90]` raises `ValueError`
12. `test_boundary_invalid_decimals_raise_value_error` — `[-0.01, 50]` and `[50, 100.01]` raise `ValueError`
13. `test_mixed_valid_boundaries` — `[0, 100]` expects `50`
14. `test_invalid_element_at_end_raises_value_error` — `[80, 90, "invalid"]` raises `ValueError`
15. `test_repeating_decimal_average` — `[90, 95, 93]` expects approximately `92.6666667`

## 5. How Each Test Works
- **Result assertion tests (`assertEqual`, `assertAlmostEqual`):** Call `calculate_average(...)` with valid lists and compare the returned float against the exact or rounded expected average.
- **Error assertion tests (`with self.assertRaises(ValueError):`):** Call `calculate_average(...)` with invalid inputs and pass only if `ValueError` is raised. If the function returns a number instead of raising `ValueError`, the test fails.

## 6. Review and Verification Process
During creation of this project, the test suite was reviewed to make sure every test actually checks the return value or exception (no empty or always-passing tests). Both `py main.py` and `py -m unittest -v` were executed on Python 3.15.2, and an intentional break test was run to confirm that wrong calculation logic causes real test failures.

> **Note:** If you are submitting this project as part of an internship, review `main.py` and `test_main.py` yourself, run `py -m unittest -v` in your own terminal, and capture a real screenshot to replace the placeholder `output.png`.
