# Behaviour Comparison – Legacy vs. Modernised Module

Both `legacy/marks_calculator_legacy.py` and `refactored/marks_calculator.py` were executed against 13 valid inputs and 8 invalid inputs in `tests/test_regression.py`:

| Aspect | Legacy (`marks_calculator_legacy.py`) | Modernised (`marks_calculator.py`) | Difference? |
|---|---|---|---|
| **Normal input (`[75, 80, 85]`)** | `{'total': 240.0, 'average': 80.0, 'grade': 'B', 'status': 'Pass'}` | `{'total': 240.0, 'average': 80.0, 'grade': 'B', 'status': 'Pass'}` | Identical |
| **Zero / max marks** | `[0,0,0] -> Fail`, `[100,100,100] -> A` | `[0,0,0] -> Fail`, `[100,100,100] -> A` | Identical |
| **Grade boundaries (`49.99..90.0`)** | `Fail, D, D, C, C, B, B, A` | `Fail, D, D, C, C, B, B, A` | Identical |
| **Numeric strings (`["80.5", "90.5"]`)** | `total: 171.0, average: 85.5, grade: 'B'` | `total: 171.0, average: 85.5, grade: 'B'` | Identical |
| **Invalid inputs (`[]`, `bool`, `<0`, `>100`, `"abc"`, `NaN`, `inf`)** | Raises `ValueError` | Raises `ValueError` | Identical |
