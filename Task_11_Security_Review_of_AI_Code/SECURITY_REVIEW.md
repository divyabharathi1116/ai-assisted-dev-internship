# Security Review of AI-Generated Code – Secure Login Backend

This document reviews common security vulnerabilities often introduced by naive AI-generated login examples and explains how each issue was fixed in `app.py`, `database.py`, and `security.py`.

---

## 1. SQL Injection Vulnerability & Fix

### Example of an Insecure SQL Query (AI Draft Anti-Pattern)
```python
# UNSAFE: Never build SQL strings directly from user input
query = f"SELECT id, username, password_hash FROM users WHERE username = '{username}'"
cursor.execute(query)
```

### Explanation of SQL Injection
When user input is concatenated or formatted directly into an SQL string, an attacker can enter SQL syntax such as `' OR '1'='1` to alter the query logic, bypass authentication, or inspect/corrupt database tables.

### Secure Parameterized Query Implementation (`database.py`)
```python
cursor = conn.execute(
    "SELECT id, username, password_hash FROM users WHERE username = ?",
    (username,),
)
```
By passing `(username,)` separately with a `?` placeholder, SQLite treats the entire input strictly as a literal data value—never as executable SQL commands.

---

## 2. Plain-Text Password Storage & Fix

### Example of Unsafe Plain-Text Storage (AI Draft Anti-Pattern)
```python
# UNSAFE: Storing plain-text passwords directly in the database
conn.execute(
    "INSERT INTO users (username, password) VALUES (?, ?)",
    (username, password),
)
```
If an attacker reads or leaks the `users.db` file, every user's password is immediately exposed—including accounts where users reused the same password on other sites.

### Explanation of Password Hashing
**Password hashing** transforms a password through a one-way, slow, salted cryptographic function (`Argon2id` via `argon2-cffi`). Even if the database is leaked:
- The original plain-text password cannot be reversed from the hash.
- Each user gets a unique random salt automatically, defeating precomputed rainbow tables.

### Secure Password Hashing Implementation (`security.py`)
```python
from argon2 import PasswordHasher

_password_hasher = PasswordHasher()

def hash_password(plain_password):
    validated = validate_password(plain_password)
    return _password_hasher.hash(validated)

def verify_password(stored_hash, plain_password):
    try:
        return _password_hasher.verify(stored_hash, plain_password)
    except (VerifyMismatchError, InvalidHashError, VerificationError):
        return False
```

---

## 3. Missing Input Validation & Fix

### Missing Input Validation Example (AI Draft Anti-Pattern)
```python
# UNSAFE: Accepts blank usernames, empty passwords, or unsafe SQL characters
def register(username, password):
    create_user(username, hash_password(password))
```

### Corrected Validation Implementation (`security.py`)
- `validate_username(username)`: Rejects non-string or blank inputs and enforces 3–30 allowed characters (`^[A-Za-z0-9_.-]{3,30}$`).
- `validate_password(password)`: Rejects blank passwords and requires at least 8 characters.
- `validate_login_inputs(username, password)`: Rejects empty usernames or passwords cleanly before hitting the database.

---

## 4. Additional Security Improvements Made
1. **Generic error messages (`database.py` & `app.py`):** Internal `sqlite3.Error` exceptions are caught and replaced with safe messages (`"Unable to complete registration."`, `"Invalid username or password."`) so database schema details and stack traces are never leaked to users.
2. **Same login error for unknown user vs. wrong password:** `login_user()` returns `"Invalid username or password."` in both cases to prevent username enumeration.
3. **Explicit connection closing (`database.py`):** Used `contextlib.closing()` around `sqlite3.connect(db_path)` so SQLite file handles close reliably after every query.
4. **No hardcoded secrets:** No real passwords, API keys, or tokens appear anywhere in the codebase.

---

## 5. Why AI-Generated Code Requires Manual Security Review
AI coding tools optimize for code that looks plausible and compiles quickly—often producing minimal examples with `f"SELECT ... '{user}'"` or plain-text `password` columns unless explicitly constrained. Developers must always audit generated code for OWASP fundamentals: parameterized queries, modern password hashing (Argon2/bcrypt), input validation, and safe error handling.
