# Test Results – Legacy, Refactored, and Regression Suites

Command executed:
```powershell
$env:PYTHONPATH="."; py -B -m pytest -v -p no:cacheprovider
```

**Observed Summary (Python 3.15.2, pytest 9.2.0):** `49 passed in 0.07s`

| Test Suite | Tests Run | Result |
|---|---|---|
| `tests/test_legacy.py` | 18 | 18 passed (`0.05s` standalone, included in `49 passed`) |
| `tests/test_refactored.py` | 10 | 10 passed |
| `tests/test_regression.py` | 21 | 21 passed |
| **Total** | **49** | **49 passed (`0` failures)** |
