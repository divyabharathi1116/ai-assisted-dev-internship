# Final Productivity Report – AI vs. Manual Development Experiment

> **Report Status:** **PENDING DATA COLLECTION (Manual Version A not yet completed).**  
> All Version A timing, defect, and quality comparison fields are intentionally left blank for your real measurements.

## 1. Experiment Objective
Compare manual development vs. AI-assisted development fairly by building two equivalent implementations of a Student Grade Calculator under identical requirements and shared tests.

## 2. Features Compared
- Validate a list of student marks (`0`–`100`, rejecting empty lists, non-numeric values, booleans, and out-of-range marks).
- Calculate `total`, `average`, and letter `grade` (`A`, `B`, `C`, `D`, `Fail`).

## 3. Experiment Method
Both versions follow `requirements.md` and are tested by `tests/shared_test_cases.json` (`13` test cases) via `tests/test_manual.py` and `tests/test_ai.py` ([EXPERIMENT_METHOD.md](EXPERIMENT_METHOD.md)).

## 4. Time Comparison
- **Version A (Manual):** *(Pending — record Start, End, Interruptions, and Active Minutes in `MANUAL_WORK_LOG.md` and `MEASUREMENT_TEMPLATE.csv`.)*
- **Version B (AI-Assisted):** *(Pending — record total prompt + review + test time if measuring your human session.)*

## 5. Defects Found and Fixed
- **Version A (Manual):** *(Pending — run `py -m pytest tests/test_manual.py -v` after your first draft and record failures fixed.)*
- **Version B (AI-Assisted):** `0` defects failed in `tests/test_ai.py` (`13/13` passed on run).

## 6. Test Results
- `tests/test_ai.py`: **13 / 13 PASSED** (`0.04s` on Python 3.15.2)
- `tests/test_manual.py`: **0 / 13 passed** (`13 failed` with `NotImplementedError` because `manual_version/grade_calculator.py` is a starter template waiting for your manual code).

## 7. Code Quality Comparison
See [CODE_QUALITY_COMPARISON.md](CODE_QUALITY_COMPARISON.md) (complete Version A column after finishing manual implementation).

## 8. AI Strengths
- Quickly produced modular helper functions (`_validate_single_mark`, `_determine_grade`), edge-case guards (`bool`, `math.isfinite`), and parameterized test suites.

## 9. AI Limitations
- AI generation alone cannot tell you how fast *you* code manually or whether AI code needs extra review time on larger, less-specified tasks—only honest real measurement answers that.

## 10. Final Conclusion
*(Pending — complete `manual_version/grade_calculator.py` without AI, fill `MEASUREMENT_TEMPLATE.csv`, and write your evidence-based conclusion here without assuming AI is automatically faster or better.)*

## 11. What I Would Change in a Future Experiment
- Test a larger multi-file feature (e.g., adding persistence + CLI/API) and reverse task order across multiple participants to reduce learning-effect bias.
