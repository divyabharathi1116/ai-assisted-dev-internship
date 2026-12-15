# Test Results – Python vs. JavaScript Identical Test Suite

All 10 test cases from `test_cases.json` were executed on both **Python 3.15.2** (`py -B test_python.py`) and **Node.js v20.18.0** (`node test_javascript.js`).

| # | Test Case | Marks Input | Expected Result | Python Result | JavaScript Result | Status |
|---|---|---|---|---|---|---|
| 1 | Normal marks | `[80, 90, 100]` | `270`, `90`, `A` | `total: 270.0, average: 90.0, grade: 'A'` | `{"total":270,"average":90,"grade":"A"}` | Pass |
| 2 | Full marks | `[100, 100, 100]` | `300`, `100`, `A` | `total: 300.0, average: 100.0, grade: 'A'` | `{"total":300,"average":100,"grade":"A"}` | Pass |
| 3 | Zero marks | `[0, 0, 0]` | `0`, `0`, `Fail` | `total: 0.0, average: 0.0, grade: 'Fail'` | `{"total":0,"average":0,"grade":"Fail"}` | Pass |
| 4 | Decimal marks | `[80.5, 90.5, 85]` | `256`, `85.33`, `B` | `total: 256.0, average: 85.33, grade: 'B'` | `{"total":256,"average":85.33,"grade":"B"}` | Pass |
| 5 | Repeating decimal marks | `[90, 95, 93]` | `278`, `92.67`, `A` | `total: 278.0, average: 92.67, grade: 'A'` | `{"total":278,"average":92.67,"grade":"A"}` | Pass |
| 6 | Invalid negative mark | `[80, -5, 90]` | Error raised/thrown | `ValueError` raised | `Error` thrown | Pass |
| 7 | Mark greater than 100 | `[80, 105, 90]` | Error raised/thrown | `ValueError` raised | `Error` thrown | Pass |
| 8 | Empty marks list | `[]` | Error raised/thrown | `ValueError` raised | `Error` thrown | Pass |
| 9 | Empty string mark | `["", 90]` | Error raised/thrown | `ValueError` raised | `Error` thrown | Pass |
| 10 | Non-numeric input | `["abc", 90]` | Error raised/thrown | `ValueError` raised | `Error` thrown | Pass |

**Summary:**
- Python (`py -B test_python.py`): `Ran 1 test in 0.002s` (with 10 subTests) — `OK`
- JavaScript (`node test_javascript.js`): `Ran 10 JavaScript test cases: ALL PASSED`
