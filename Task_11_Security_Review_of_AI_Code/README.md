Done: Developed and tested a secure Python login backend with password hashing, SQL injection prevention and input validation.

# Secure Login Backend

## Project Overview
A beginner-friendly Python and SQLite login backend demonstrating how to identify and fix common security vulnerabilities in AI-generated authentication code, including SQL injection, plain-text password storage, missing input validation, and verbose database errors.

## Features
- User registration with username and password validation.
- User login with constant generic failure messages (`Invalid username or password.`).
- **Argon2id** password hashing and verification via `argon2-cffi`.
- Parameterized SQLite queries (`?` placeholders) to prevent SQL injection.
- Duplicate username detection using SQLite `UNIQUE` constraint + safe error handling.
- Automatic SQLite database and `users` table creation (`users.db`) when executed.
- Built-in automated security test suite (`py app.py --test`).

## Project Files
- `app.py` — Registration/login backend logic, interactive CLI, and `TestSecureLoginBackend` suite.
- `database.py` — SQLite connection helper, table setup, and parameterized queries.
- `security.py` — Input validation rules and Argon2 password hashing/verification.
- `requirements.txt` — Python package dependency (`argon2-cffi>=25.1.0`).
- `SECURITY_REVIEW.md` — Vulnerable vs. secure code examples and explanation of fixes.
- `TEST_CASES.md` — Automated and CLI test cases using made-up test users.
- `README.md` — Project setup, run instructions, and lessons learned.

## Python Installation Requirements
- **Python 3** (verified on **Python 3.15.2**)
- `argon2-cffi>=25.1.0`

## Installation Commands
From inside `Task_11_Security_Review_of_AI_Code`:

```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_11_Security_Review_of_AI_Code
py -m pip install -r requirements.txt
```

*(On systems where `python` is mapped directly, you can use `python` instead of `py`.)*

## Execution Commands
Run the interactive login backend:

```powershell
py app.py
```

## Test Commands
Run all 8 security and functional unit tests:

```powershell
py app.py --test
```

## Expected Outputs

### Automated Tests (`py app.py --test`)
```text
test_1_successful_registration (__main__.TestSecureLoginBackend.test_1_successful_registration) ... ok
test_2_successful_login (__main__.TestSecureLoginBackend.test_2_successful_login) ... ok
test_3_incorrect_password (__main__.TestSecureLoginBackend.test_3_incorrect_password) ... ok
test_4_empty_username (__main__.TestSecureLoginBackend.test_4_empty_username) ... ok
test_5_empty_password (__main__.TestSecureLoginBackend.test_5_empty_password) ... ok
test_6_duplicate_username (__main__.TestSecureLoginBackend.test_6_duplicate_username) ... ok
test_7_sql_injection_style_input (__main__.TestSecureLoginBackend.test_7_sql_injection_style_input) ... ok
test_8_password_hash_verification (__main__.TestSecureLoginBackend.test_8_password_hash_verification) ... ok

----------------------------------------------------------------------
Ran 8 tests in 1.456s

OK
```

### Interactive CLI (`py app.py`)
```text
=== Secure Login Backend ===

1. Register
2. Login
3. Exit
Choose an option (1-3): 1
Enter username: sample_cli
Enter password (min 8 chars): DemoPass#2026
User 'sample_cli' registered successfully.
```

## Security Precautions
- Never commit `users.db` or any database containing real credentials to GitHub.
- Never hardcode real passwords, API keys, or secrets in source files.
- Always use parameterized SQL queries (`?`) and a modern salted password-hashing library such as Argon2 or bcrypt.
- Never display raw `sqlite3` tracebacks or internal database errors to end users.

## What I Learned
- **AI code needs security auditing:** AI suggestions often skip parameterized SQL or password hashing unless specifically reviewed.
- **Argon2 protects stored credentials:** Stored hashes start with `$argon2...` and use unique salts, so plain-text passwords are never saved.
- **Connection management matters on Windows:** Using `contextlib.closing()` ensures SQLite database handles close cleanly after every query.
