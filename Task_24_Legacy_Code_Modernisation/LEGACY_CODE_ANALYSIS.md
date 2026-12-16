# Legacy Code Analysis – `legacy/marks_calculator_legacy.py`

> **Provenance Note:** This is a clearly labelled practice legacy module created specifically for this modernisation exercise (not a third-party open-source project).

## 1. Original Behaviour & Fixed Grading Rule
`process_marks(m_list)` accepts a non-empty list of marks (`0` to `100`), computes `total` and `average` (rounded to 2 decimal places), and returns a dictionary `{"total", "average", "grade", "status"}`:
- **Grades:** `A` (`>= 90`), `B` (`>= 75`), `C` (`>= 60`), `D` (`>= 50`), `Fail` (`< 50`).
- **Pass/Fail:** `"Pass"` when `average >= 50`, `"Fail"` when `average < 50`.

## 2. Inputs & Outputs
- **Input:** `m_list` (`list` of numbers or numeric strings in `0..100`, non-empty, non-boolean).
- **Output:** `{"total": float, "average": float, "grade": str, "status": str}`.
- **Errors:** Raises `ValueError` on empty lists, non-list inputs, booleans, non-numeric items, `NaN`, or values outside `0..100`.

## 3. Known Limitations & Potential Risks
1. **Repeated summation loops:** `tot` is computed with a `while` loop, then summed *again* in a `for` loop to calculate `avg`.
2. **Poorly separated responsibilities:** Validation, total, average, grade, and pass/fail logic are all packed inside one 55-line `process_marks()` function.
3. **Older style idioms:** Uses `type(val) == bool`, bare `except Exception:`, `i = i + 1` counters, and cryptic variable names (`m_list`, `tot`, `s`, `c`, `g`, `pf`).
4. **Modernisation risk:** Any refactoring or type-hint upgrade must keep exact grade boundary behaviour (`49.99` vs `50.0`, `74.99` vs `75.0`, `89.99` vs `90.0`) and `ValueError` validation identical.
