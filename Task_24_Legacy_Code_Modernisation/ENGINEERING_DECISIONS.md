# Engineering Decisions & Trade-Offs

## Decision 1: Keeping `legacy/marks_calculator_legacy.py` Unchanged
- **Decision:** Created `refactored/marks_calculator.py` in a parallel folder rather than overwriting the legacy file in place.
- **Alternative:** Refactor `legacy/marks_calculator_legacy.py` directly and rely only on Git history to view the original.
- **Trade-Off:** Keeping both files side by side allows automated `test_regression.py` to execute both implementations on identical inputs in every test run, at the small cost of keeping two module files during the migration window.

## Decision 2: Writing Regression Tests Before Refactoring
- **Decision:** Wrote and ran all 18 tests in `tests/test_legacy.py` before writing any refactored code, then added `tests/test_regression.py` to compare legacy vs. modernised outputs.
- **Alternative:** Refactor first and write unit tests afterward.
- **Trade-Off:** Writing tests first takes slightly more initial setup, but eliminates guesswork about edge cases like `"80.5"` string marks, `bool` rejection, and `49.99` vs `50.0` grade boundaries.
