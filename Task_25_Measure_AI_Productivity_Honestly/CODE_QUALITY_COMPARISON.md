# Code Quality Comparison

> **Status:** **Pending manual Version A implementation.**

| Quality Dimension | Version A (Manual) | Version B (AI-Assisted) |
|---|---|---|
| **Readability & naming** | *(Complete `manual_version/grade_calculator.py` first, then review)* | Split into `_validate_single_mark`, `_determine_grade`, and `calculate_student_grades` with docstrings |
| **Maintainability** | *(Evaluate after manual coding)* | Clear helper boundaries and single responsibility |
| **Edge-case handling** | *(Evaluate via `tests/test_manual.py`)* | Handles `bool`, `NaN`, `inf`, empty list, non-list, and boundaries (`13/13` passed) |
| **External dependencies** | Standard library only | Standard library only (`math`) |
