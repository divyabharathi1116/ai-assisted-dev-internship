# AI Usage Log – Legacy Code Modernisation

- **Phase 1–2:** Created the practice legacy module (`legacy/marks_calculator_legacy.py`) and drafted initial baseline boundary/invalid-input tests (`tests/test_legacy.py`); ran all 18 tests before refactoring (`18 passed`).
- **Phase 3–4:** Used AI to propose clean modular function splits, `TypedDict` return annotations, and `math.isfinite()` validation in `refactored/marks_calculator.py`.
- **Phase 5:** Verified zero behavioural drift by running `tests/test_regression.py` alongside `tests/test_legacy.py` and `tests/test_refactored.py` (`49 passed in 0.07s`).
