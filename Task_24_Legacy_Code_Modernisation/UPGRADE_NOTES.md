# Upgrade Notes (Phase 4)

Targeted modernisation upgrades applied in `refactored/marks_calculator.py` without adding external dependencies or changing grading rules:
1. **Python 3 Type Annotations & `TypedDict`:** Added `MarkReport(TypedDict)` and explicit parameter/return type hints (`int | float | str`, `Sequence[...]`, `list[float]`, `float`, `str`) for IDE static checking and clearer API contracts.
2. **Cleaner Finite-Number Validation:** Replaced `num != num` with `math.isfinite(numeric_mark)` so `NaN`, `inf`, and `-inf` are handled consistently and readably.
3. **Reusable Validation Boundary:** Separated `validate_mark()` and `validate_marks_list()` so callers and unit tests can validate marks independently of reporting.
