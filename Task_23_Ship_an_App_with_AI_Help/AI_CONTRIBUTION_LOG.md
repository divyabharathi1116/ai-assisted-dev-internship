# AI Contribution Log – Student Study Planner

| Component | How AI Helped | What Was Reviewed & Changed | How Tested |
|---|---|---|---|
| `database.py` | Scaffolded `users` and `study_tasks` schema + helpers | Added `PRAGMA foreign_keys = ON`, `contextlib.closing()`, and custom `DuplicateEmailError`/`DatabaseError` so raw SQLite tracebacks never leak. | Tested in `test_auth.py` & `test_tasks.py` |
| `auth.py` | Drafted registration/login validation & Argon2 hashing | Verified `PasswordHasher()` (Argon2id) and enforced constant `"Invalid email or password."` error to avoid username enumeration. | `test_registration_and_login_success`, `test_login_failure_wrong_password` |
| `tasks.py` | Drafted CRUD queries | Enforced `WHERE id = ? AND user_id = ?` on every update, toggle, and delete query for strict user isolation. | `test_user_data_isolation` |
| `app.py` | Scaffolded Flask routes & CSRF check | **Rejected** a fallback default `SECRET_KEY = "dev"` suggestion and instead raised `RuntimeError` if `FLASK_SECRET_KEY` is missing or still a placeholder; added `hmac.compare_digest` CSRF protection on all POST routes. | `test_csrf_protection_blocks_missing_token` + full suite (`10 passed`) |
| `templates/` & `static/` | Drafted responsive base/auth/dashboard templates | Checked Jinja2 auto-escaping and added CSRF hidden inputs to every `<form method="post">`. | Verified via Flask `test_client()` |
