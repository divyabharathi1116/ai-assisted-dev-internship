# Refactoring Notes (Phase 3)

Changes made when creating `refactored/marks_calculator.py` from `legacy/marks_calculator_legacy.py`:
1. **Split monolithic `process_marks()` into small single-purpose functions:**
   - `validate_mark()`
   - `validate_marks_list()`
   - `calculate_total()`
   - `calculate_average()`
   - `determine_grade()`
   - `determine_status()`
   - `process_marks()`
2. **Removed repeated loops:** Replaced the duplicate `while` + `for` summation loops with Python's `sum()`.
3. **Improved naming & error handling:** Replaced `m_list`, `tot`, `s`, `c`, `g`, `pf` with readable names (`marks`, `total`, `average`, `grade`), replaced bare `except Exception:` with `except (TypeError, ValueError) as exc:`, and replaced `type(val) == bool` with `isinstance(raw_value, bool)`.
4. **Preserved original legacy file:** `legacy/marks_calculator_legacy.py` was left completely unmodified.
