# Test Results – Student Study Planner

Command executed in PowerShell:
```powershell
$env:PYTHONPATH="."; py -B -m pytest -v -p no:cacheprovider
```

**Observed Summary (Python 3.15.2, pytest 9.2.0):** `10 passed in 1.65s` (isolated temporary SQLite DB via `tmp_path`).

| Test File | Test Case | What Was Verified | Status |
|---|---|---|---|
| `tests/test_auth.py` | `test_registration_and_login_success` | User registration + login redirects to dashboard | PASSED |
| `tests/test_auth.py` | `test_duplicate_email_rejected` | Duplicate email returns `400` | PASSED |
| `tests/test_auth.py` | `test_invalid_registration_input` | Bad name/email/short password rejected (`400`) | PASSED |
| `tests/test_auth.py` | `test_login_failure_wrong_password` | Wrong password returns `401` | PASSED |
| `tests/test_auth.py` | `test_logout_blocks_dashboard` | `POST /logout` clears session and blocks `/dashboard` | PASSED |
| `tests/test_auth.py` | `test_unauthenticated_access_redirects` | Unauthenticated `GET /dashboard` redirects to `/login` | PASSED |
| `tests/test_auth.py` | `test_csrf_protection_blocks_missing_token` | `POST` without CSRF token returns `403` | PASSED |
| `tests/test_tasks.py` | `test_add_update_toggle_and_delete_task` | Full study task add, toggle, edit, and delete | PASSED |
| `tests/test_tasks.py` | `test_invalid_task_input_rejected` | Blank title rejected (`400`) | PASSED |
| `tests/test_tasks.py` | `test_user_data_isolation` | User B cannot see, update, or delete User A's task (`404`) | PASSED |
