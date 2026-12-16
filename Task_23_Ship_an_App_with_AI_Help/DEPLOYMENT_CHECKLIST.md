# Deployment Readiness Checklist

- [x] `requirements.txt` lists `Flask`, `argon2-cffi`, `gunicorn`, and `pytest`
- [x] `Procfile` configured (`web: gunicorn "app:create_app()"`)
- [x] `.env` and `*.db` excluded in `.gitignore`
- [x] `.env.example` contains placeholder values only (no real secrets)
- [x] No default fallback production `SECRET_KEY` in `app.py`
- [x] Argon2id password hashing + parameterized SQLite queries + CSRF protection implemented
- [x] All 10 automated pytest cases passed locally (`10 passed in 1.65s`)
- [ ] Create/connect hosting account manually and set `FLASK_SECRET_KEY` in platform settings
- [ ] Deploy and verify live HTTPS URL manually
