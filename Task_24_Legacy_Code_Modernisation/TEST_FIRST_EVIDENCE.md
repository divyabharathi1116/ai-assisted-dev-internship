# Test-First Evidence (Phase 2 Baseline)

Before creating `refactored/marks_calculator.py`, `tests/test_legacy.py` was written and executed directly against the untouched `legacy/marks_calculator_legacy.py` module.

## Command Executed
```powershell
$env:PYTHONPATH="."; py -B -m pytest tests/test_legacy.py -v -p no:cacheprovider
```

## Baseline Result Observed
- **Python:** `3.15.2`, **pytest:** `9.2.0`
- **Collected:** `18` parametrized test cases (normal marks, zero/minimum marks, maximum marks, 8 grade boundaries `49.99`/`50.0`/`59.99`/`60.0`/`74.99`/`75.0`/`89.99`/`90.0`, and 7 invalid inputs).
- **Result:** `18 passed in 0.05s`

Locking in these 18 baseline cases first ensured that subsequent refactoring and type-hint upgrades could be verified immediately against original behaviour.
