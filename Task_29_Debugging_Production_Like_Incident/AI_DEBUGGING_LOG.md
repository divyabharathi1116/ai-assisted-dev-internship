# AI Debugging Log – Evaluating AI Suggestions

| # | AI Debugging Suggestion | Classification | Evaluation |
|---|---|---|---|
| 1 | "Check `if not isinstance(payload, dict):` and validate `isinstance(raw_email, str)` before `.strip()`." | **Correct** | Eliminates both `TypeError` (non-JSON) and `AttributeError` (`None` email) cleanly with HTTP `400`. |
| 2 | "Normalize `email = raw_email.strip().lower()` before duplicate checking." | **Correct** | Prevents `Aarav@Example.EDU` from bypassing duplicate detection. |
| 3 | "Wrap `register_student` in a broad `try/except Exception: return 400` inside `student_service.py`." | **Incorrect** | Catching *all* exceptions as `400` would hide genuine `500` server bugs (like database outages) and swallow `DuplicateStudentError`. |
| 4 | "Keep `except LookupError:` for duplicates and add `.get('email')`." | **Incomplete** | Using `.get()` fixes `KeyError` here, but catching broad `LookupError` in `app.py` is still risky—creating a dedicated `DuplicateStudentError` is much safer. |
