# AI Development Log (Version B)

## Prompt Given to AI
> "Implement `calculate_student_grades(marks)` in `ai_version/grade_calculator.py` matching `requirements.md`: validate a non-empty list of finite numbers (`0`–`100`, rejecting booleans and non-numeric values with `ValueError`), compute `total` and `average` rounded to 2 decimal places, and assign grade `A`/`B`/`C`/`D`/`Fail`."

## Suggestions Received & Accepted / Modified
- **Accepted:** Small private helpers (`_validate_single_mark`, `_determine_grade`), explicit `isinstance(raw_value, bool)` check, and `math.isfinite()` check.
- **Reviewed & Verified:** Confirmed `round(total / len(validated), 2)` matches `requirements.md` and ran `py -B -m pytest tests/test_ai.py -v` (`13 passed in 0.04s`).
- **Active Timing Note:** Because this version was generated inside an automated agent session rather than timed during a manual human coding sprint, human active minutes are left unrecorded (`Pending` / `N/A`) rather than inventing fake human speed metrics.
