# Experiment Method & Fairness Rules

1. **Identical Specification:** Both `manual_version/grade_calculator.py` and `ai_version/grade_calculator.py` implement `calculate_student_grades(marks)` from `requirements.md`.
2. **Identical Shared Tests:** Both versions run against `tests/shared_test_cases.json` (13 cases covering valid marks, zero, maximum, decimals, 5 grade boundaries, empty list, negative, `>100`, and non-numeric input).
3. **Identical Environment:** Python 3.15.2 + pytest 9.2.0 on Windows.
4. **Honest Timing Separation:** Active development time (hands-on coding/debugging) is recorded separately from interruptions and total elapsed wall-clock time in `MANUAL_WORK_LOG.md` and `MEASUREMENT_TEMPLATE.csv`.
5. **No Bias:** Neither version gets extra unrequested features, and Version A is left as a clean starter template so the manual effort is genuinely human-written.
