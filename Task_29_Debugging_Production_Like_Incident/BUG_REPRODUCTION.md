# Bug Reproduction Steps (Before Fix)

Running the initial buggy version of `student_service.py` with `app.test_client()` reproduced all four failures:

1. **Valid student:** `POST /register` with `{"name": "Aarav", "email": "aarav@example.edu"}` → `201 Created`.
2. **Mixed-case duplicate:** `POST /register` with `{"name": "Aarav", "email": "Aarav@Example.EDU"}` → returned `201 Created` (should be `409 Conflict`).
3. **Null email:** `POST /register` with `{"name": "Meera", "email": None}` → returned `500 Internal Server Error` (`AttributeError`).
4. **Missing `"email"` key:** `POST /register` with `{"name": "Meera"}` → raised `KeyError`, which was caught by `except LookupError:` and returned misleading `409 Conflict` instead of `400 Bad Request`.
5. **Non-JSON body:** `POST /register` with `data="bad"` → returned `500 Internal Server Error` (`TypeError`).
