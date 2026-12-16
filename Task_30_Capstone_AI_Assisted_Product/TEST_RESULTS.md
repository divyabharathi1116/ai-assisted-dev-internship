# Test Results – Student Career Roadmap Advisor

## Verification Command Executed
```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_30_Capstone_AI_Assisted_Product
$env:PYTHONPATH="."
py -B -m pytest -v -p no:cacheprovider
node --check static/script.js
```

## Actual Observed Output (`2026-12-16`)
- **Python Environment:** Python `3.15.2`, `pytest` `9.2.0`
- **Test Summary:** `9 passed in 0.25s`
- **JavaScript Syntax Check:** `node --check static/script.js` exited with code `0` (no syntax errors).

## Individual Test Cases Verified
| Test Function | File | Scope | Result |
| --- | --- | --- | --- |
| `test_home_and_resources_pages_load` | `tests/test_app.py` | GET `/` and `/resources` HTTP 200 & content | PASSED |
| `test_advisor_get_and_valid_post_saves_roadmap` | `tests/test_app.py` | Form GET, valid POST redirect, SQLite save | PASSED |
| `test_advisor_invalid_input_returns_400_with_errors` | `tests/test_app.py` | Empty name + percentage `150` returns HTTP 400 | PASSED |
| `test_missing_roadmap_returns_404` | `tests/test_app.py` | Unknown `/roadmap/9999` returns HTTP 404 | PASSED |
| `test_valid_pcm_software_roadmap` | `tests/test_career_engine.py` | Exact track match + rule disclaimer check | PASSED |
| `test_cross_disciplinary_fallback_roadmap` | `tests/test_career_engine.py` | Fallback generation for unmapped pair | PASSED |
| `test_empty_student_name_rejected` | `tests/test_career_engine.py` | Whitespace-only student name rejection | PASSED |
| `test_invalid_percentage_rejected` | `tests/test_career_engine.py` | Range `> 100` and text percentage `"ninety"` | PASSED |
| `test_build_roadmap_raises_value_error_on_invalid_input` | `tests/test_career_engine.py` | `ValueError` raised on invalid dictionary | PASSED |
