Modernised a legacy Python student marks calculator into clean, type-annotated functions without changing any calculation or grading rules.
Existing behaviour was protected by writing baseline tests first, keeping the original module untouched, and running automated regression tests across both versions.

# Legacy Student Marks Calculator Modernisation

## Project Overview
This project demonstrates a safe five-phase modernisation workflow on a practice legacy module (`legacy/marks_calculator_legacy.py` — clearly labelled as a simulated legacy file, not an external third-party project).

## Original Module Explanation
`legacy/marks_calculator_legacy.py` contains a working but poorly structured `process_marks()` function with repeated `while`/`for` summation loops, mixed validation/formatting, bare `except Exception:`, and short variable names (`tot`, `s`, `c`, `g`, `pf`). It calculates total marks, average marks, letter grade (`A`/`B`/`C`/`D`/`Fail`), and `Pass`/`Fail` status.

## Modernisation Phases
1. **Phase 1 – Preserve original:** Documented `legacy/marks_calculator_legacy.py` in [LEGACY_CODE_ANALYSIS.md](LEGACY_CODE_ANALYSIS.md) and left it unmodified.
2. **Phase 2 – Tests first:** Wrote and ran 18 tests in `tests/test_legacy.py` before refactoring ([TEST_FIRST_EVIDENCE.md](TEST_FIRST_EVIDENCE.md)).
3. **Phase 3 – Refactor:** Extracted single-purpose functions in `refactored/marks_calculator.py` ([REFACTORING_NOTES.md](REFACTORING_NOTES.md)).
4. **Phase 4 – Upgrade:** Added Python 3 type hints, `TypedDict` (`MarkReport`), and `math.isfinite()` ([UPGRADE_NOTES.md](UPGRADE_NOTES.md)).
5. **Phase 5 – Regression testing:** Verified exact output parity across 21 shared cases in `tests/test_regression.py` ([BEHAVIOUR_COMPARISON.md](BEHAVIOUR_COMPARISON.md)).

## How to Run Both Versions (Windows PowerShell)
```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_24_Legacy_Code_Modernisation
$env:PYTHONPATH="."
py legacy/marks_calculator_legacy.py
py refactored/marks_calculator.py
```

## How to Run Tests & Observed Results
```powershell
$env:PYTHONPATH="."; py -m pytest -v
```
- **Observed Result:** `49 passed in 0.07s` (`18` legacy tests + `10` refactored tests + `21` regression comparison tests).

## Risk Management & Engineering Decisions
- Risks (grade boundaries, `bool` values, `NaN`, rounding) and mitigations are documented in [MODERNISATION_RISKS.md](MODERNISATION_RISKS.md).
- Two key trade-offs are explained in [ENGINEERING_DECISIONS.md](ENGINEERING_DECISIONS.md).

## Screenshot Instructions
See [screenshots/README.md](screenshots/README.md).

## What I Learned
- Writing baseline tests before changing legacy code removes fear when refactoring.
- Keeping the legacy module alongside the refactored module enables direct regression comparisons.

## What I Would Improve Next Time
- Add `mypy` static type checking in CI to verify `MarkReport` annotations automatically.

## AI Usage Disclosure
- AI assisted with refactoring suggestions, type hints, and documentation; all 49 `pytest` checks were executed locally on Python 3.15.2 ([AI_USAGE_LOG.md](AI_USAGE_LOG.md)).
