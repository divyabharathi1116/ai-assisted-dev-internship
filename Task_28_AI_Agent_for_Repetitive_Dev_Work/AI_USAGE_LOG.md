# AI Usage Log – Task 28

- **What AI Helped With:** Structuring `git_reader.py`, `changelog_generator.py`, `ai_service.py`, `review.py`, and mocked `pytest` cases.
- **What I Verified Myself:** Ran `py main.py --no-interactive` against `sample_commits.txt` (confirming clear `"NOT AI-generated"` fallback notice) and executed all 10 `pytest` tests (`10 passed in 0.22s`), verifying missing-key fallback, mocked API timeout fallback, and human edit/reject flows.
