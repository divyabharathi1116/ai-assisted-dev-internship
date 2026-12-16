# Modernisation Risks & Mitigations

| Risk Area | Potential Problem | How Risk Was Reduced |
|---|---|---|
| **Behaviour changes** | Changing rounding or division could shift totals/averages slightly | Kept `round(..., 2)` identically in `calculate_total()` and `calculate_average()`, verified via 13 valid-input regression cases. |
| **Input compatibility** | Callers passing numeric strings like `"80.5"` or non-list values | Preserved `float(raw_value)` conversion and `isinstance(marks, list)` check, tested in `test_regression.py`. |
| **Grade-boundary risks** | Off-by-one (`>` vs `>=`) at `50`, `60`, `75`, `90` | Parametrized boundary tests at `49.99`, `50.0`, `59.99`, `60.0`, `74.99`, `75.0`, `89.99`, `90.0` before refactoring. |
| **Data handling risks** | `bool` subclassing `int`, `NaN`, or `inf` sneaking past checks | Explicit `isinstance(raw_value, bool)` and `math.isfinite()` checks verified in regression tests. |
| **Dependency risks** | Adding third-party libraries to a legacy script | Zero external runtime dependencies added (stdlib `math`, `typing`, `collections.abc` only). |
| **Regression risks** | Silent differences between legacy and refactored outputs | `tests/test_regression.py` asserts `refactored_process(x) == legacy_process(x)` directly across all 21 shared cases. |
