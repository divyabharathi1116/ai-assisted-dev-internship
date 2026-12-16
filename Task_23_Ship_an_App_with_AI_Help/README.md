A full-stack Student Study Planner built with Python, Flask, SQLite, Argon2 authentication, and CSRF protection.
This application helps students register securely, manage personal study tasks with subjects, priorities, and due dates, and prepare safely for production deployment.

# Student Study Planner

## Overview
Built with AI assistance and reviewed line by line, the **Student Study Planner** demonstrates a complete, beginner-friendly web app with user authentication, strict user-level data isolation, automated `pytest` verification, and deployment configuration.

## Features
- User registration, login, and `POST`-protected logout.
- Argon2id password hashing (`argon2-cffi`)—no plain-text passwords stored.
- Parameterized SQLite queries (`?`) for `users` and `study_tasks`.
- Add, view, edit, toggle completed, and delete study tasks.
- Set subject, priority (`Low`, `Medium`, `High`), and due date (`YYYY-MM-DD`).
- Strict user isolation: logged-in students can only view and modify their own tasks.
- CSRF token validation on every `POST` form and responsive UI.

## Technology Stack & Database Design
- **Backend:** Python 3.15.2, Flask, Gunicorn, Argon2 (`argon2-cffi`)
- **Database:** SQLite (`users` table + `study_tasks` table linked via `user_id FOREIGN KEY`)
- **Frontend:** Jinja2 HTML templates, CSS3, JavaScript
- **Testing:** Pytest (using isolated temporary SQLite databases)

## Authentication & Security
- Passwords hashed with `Argon2id` and validated (`>= 8` chars).
- `FLASK_SECRET_KEY` loaded from environment / `.env` with **no default production fallback**.
- CSRF tokens checked with `hmac.compare_digest` on every `POST` route.
- Generic login error messages (`Invalid email or password.`) and safe database errors.

## Installation & Run Commands (Windows PowerShell)
1. Open the folder and install local packages:
   ```powershell
   cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_23_Ship_an_App_with_AI_Help
   py -m pip install Flask argon2-cffi pytest
   ```
   *(On Linux/cloud deployment, `gunicorn` is also installed from `requirements.txt`.)*
2. Generate a local `FLASK_SECRET_KEY` for this PowerShell session (or copy `.env.example` to `.env`):
   ```powershell
   $env:FLASK_SECRET_KEY = (py -c "import secrets; print(secrets.token_hex(32))")
   ```
3. Run the app locally:
   ```powershell
   py app.py
   ```
   Open `http://127.0.0.1:5000` in your browser.

## Test Commands
```powershell
$env:PYTHONPATH="."; py -m pytest -v
```
**Observed Test Result:** `10 passed in 1.65s` (covering auth, duplicate emails, CSRF, CRUD, invalid inputs, and user isolation).

## Deployment Instructions & Actual Status
- **Actual Status:** **Verified locally (`10/10` tests passed); NOT deployed to a live cloud URL.**
- Deployment preparation files (`Procfile`, `requirements.txt`, `.env.example`, `DEPLOYMENT_GUIDE.md`, `DEPLOYMENT_CHECKLIST.md`) are included for manual hosting setup when ready.

## Screenshot Instructions
See [screenshots/README.md](screenshots/README.md).

## AI Contribution & Engineering Decisions
- AI helped scaffold modules, templates, and tests; human review added strict `FLASK_SECRET_KEY` enforcement, CSRF checks, and `WHERE id = ? AND user_id = ?` isolation ([AI_CONTRIBUTION_LOG.md](AI_CONTRIBUTION_LOG.md)).
- Two documented engineering trade-offs (Flask vs. FastAPI/Django, SQLite vs. PostgreSQL) are in [ENGINEERING_DECISIONS.md](ENGINEERING_DECISIONS.md).

## What I Learned
- Never ship a hardcoded fallback `SECRET_KEY` or skip CSRF protection on session-based forms.
- Automated `pytest` fixtures with `tmp_path` make testing database isolation fast and repeatable.

## What I Would Improve Next Time
- Add due-date filtering/sorting on the dashboard and support PostgreSQL via `DATABASE_URL` for multi-instance cloud hosting.
