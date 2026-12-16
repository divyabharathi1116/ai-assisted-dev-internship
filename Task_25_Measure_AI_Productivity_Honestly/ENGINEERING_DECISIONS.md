# Engineering Decisions & Trade-Offs

## Decision 1: Using Identical Requirements and Shared JSON Test Cases
- **Decision:** Defined one shared `requirements.md` and one shared `tests/shared_test_cases.json` for both `manual_version` and `ai_version`.
- **Alternative:** Let each version invent its own function signatures and separate test cases.
- **Trade-Off:** Shared tests require sticking strictly to `calculate_student_grades(marks)` and exact return keys (`total`, `average`, `grade`), but guarantee an apples-to-apples comparison with zero test bias.

## Decision 2: Separating Active Development Time from Elapsed Time
- **Decision:** Track `active_time_minutes`, `interruptions_minutes`, and `elapsed_time_minutes` separately in `MANUAL_WORK_LOG.md` and `MEASUREMENT_TEMPLATE.csv`.
- **Alternative:** Record only wall-clock start-to-end time.
- **Trade-Off:** Tracking interruptions takes a few extra seconds of note-taking, but prevents breaks or distractions from unfairly skewing manual vs. AI productivity comparisons.
