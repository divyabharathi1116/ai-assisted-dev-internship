# Test Results – Correctness & Output Equivalence

Executed via:
```powershell
py test_performance.py
```

**Observed Summary (Python 3.15.2):** `Ran 5 tests in 0.083s — OK`

| # | Test Case | Input Summary | Expected Result | Slow vs. Optimized Match | Status |
|---|---|---|---|---|---|
| 1 | `test_1_empty_list` | `[]` | `[]` | Both returned `[]` | Pass |
| 2 | `test_2_no_duplicates` | `[1, 2, 3, 4, 5]` | `[]` | Both returned `[]` | Pass |
| 3 | `test_3_duplicate_values` | `[4, 2, 7, 2, 9, 4, 1, 7]` | `[4, 2, 7]` | Both returned `[4, 2, 7]` | Pass |
| 4 | `test_4_repeated_values` | `[5, 5, 5, 5, 5]` and `[9, 3, 9, 9, 3, 3]` | `[5]` and `[9, 3]` | Both returned identical lists | Pass |
| 5 | `test_5_large_sample_input` | `list(range(1500)) + list(range(0, 300))` | `list(range(0, 300))` | Both returned identical 300-item list | Pass |
