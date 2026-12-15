# Test Cases – Secure Login Backend

All test cases below use **made-up test users only** and are implemented in `TestSecureLoginBackend` inside `app.py`.

**Command executed:**
```powershell
py app.py --test
```

**Verified Run Summary (Python 3.15.2):**
`Ran 8 tests in 1.456s — OK`

---

## Automated Test Cases

| # | Test Method | Made-Up Test Input | Expected Result | Observed Status |
|---|---|---|---|---|
| 1 | `test_1_successful_registration` | `username="sample_user1"`, `password="TestPass#2026"` | Returns `(True, "User 'sample_user1' registered successfully.")` | Passed (`ok`) |
| 2 | `test_2_successful_login` | `username="sample_user1"`, `password="TestPass#2026"` | Returns `(True, "Login successful. Welcome, sample_user1!")` | Passed (`ok`) |
| 3 | `test_3_incorrect_password` | `username="sample_user1"`, `password="WrongPass#999"` | Returns `(False, "Invalid username or password.")` | Passed (`ok`) |
| 4 | `test_4_empty_username` | Register `"   "`, Login `""` | Both fail with error message mentioning `"empty"` | Passed (`ok`) |
| 5 | `test_5_empty_password` | Register `("sample_user2", "")`, Login `("sample_user2", "")` | Both fail with error message mentioning `"empty"` | Passed (`ok`) |
| 6 | `test_6_duplicate_username` | Register `"sample_user1"` a second time | Returns `(False, "Username already exists.")` | Passed (`ok`) |
| 7 | `test_7_sql_injection_style_input` | Login `"' OR '1'='1"`, Register `"bad'; DROP TABLE users;--"` | Login fails with `"Invalid username or password."`; registration rejects unsafe username | Passed (`ok`) |
| 8 | `test_8_password_hash_verification` | Register `("sample_user3", "TestPass#2026")` and inspect DB row | Stored hash `!=` plain text, starts with `$argon2`, `verify_password()` returns `True` for correct password and `False` for `"WrongPass"` | Passed (`ok`) |

## Interactive CLI Verification
Tested `py app.py` interactively with `sample_cli` / `DemoPass#2026`:
- Registration printed: `User 'sample_cli' registered successfully.`
- Login with `WrongPass` printed: `Invalid username or password.`
- Login with `DemoPass#2026` printed: `Login successful. Welcome, sample_cli!`
- Exit (`3`) printed: `Goodbye!` (exit code `0`).
