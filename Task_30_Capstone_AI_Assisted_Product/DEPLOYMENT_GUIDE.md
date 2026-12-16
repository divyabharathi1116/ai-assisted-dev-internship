# Deployment Guide – Student Career Roadmap Advisor

> Note: This project has been verified locally. Do **not** deploy to production without replacing the development server (`app.run`) and local secret key.

## 1. Preparing Environment Variables
1. Copy `.env.example` to `.env`:
   ```powershell
   Copy-Item .env.example .env
   ```
2. Generate a strong random `FLASK_SECRET_KEY`:
   ```powershell
   py -c "import secrets; print(secrets.token_hex(32))"
   ```
3. Paste the generated value into `.env` (never commit `.env`).

## 2. Local Production-Style Check (Example with Waitress on Windows)
If deploying on Windows or a Linux host:
- On Linux PaaS (e.g., Render / Railway / PythonAnywhere), install `gunicorn` and run:
  `gunicorn "app:create_app()"`
- On Windows servers, `waitress` (`waitress-serve --call "app:create_app"`) can serve WSGI cleanly.
- Point `DATABASE_PATH` to a persistent disk volume so `career_advisor.db` is not wiped on container restarts.

## 3. Pre-Deployment Checklist
- [ ] `FLASK_SECRET_KEY` is set from a secure random value (not the dev fallback).
- [ ] Debug mode (`debug=False`) is disabled.
- [ ] All `pytest` checks pass in the target environment.
- [ ] HTTPS is enforced by the reverse proxy or hosting provider.
