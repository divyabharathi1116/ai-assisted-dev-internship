# Security Checklist (AI-Assisted Development)

- [ ] Zero hardcoded passwords, API keys, tokens, or fallback production `SECRET_KEY` values.
- [ ] `.env` is in `.gitignore`; only `.env.example` with placeholders is committed.
- [ ] No real user data or confidential code was pasted into unapproved AI prompts.
- [ ] All SQL queries use parameterized placeholders (`?` or driver bindings)—no f-string SQL.
- [ ] Passwords are hashed with a strong salted algorithm (Argon2 or bcrypt)—never plain text.
- [ ] User inputs are validated server-side (`type`, length, range, format).
- [ ] Session cookies (`HttpOnly`, `SameSite`) and CSRF protection are enabled on form POST routes.
- [ ] Authenticated queries enforce ownership checks (`WHERE id = ? AND user_id = ?`).
- [ ] Error messages do not expose stack traces or database internals to end users.
