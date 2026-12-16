# Deployment Guide – Student Study Planner

> **Deployment Status:** **Prepared for deployment, NOT yet deployed.**  
> No hosting account was created and no live URL exists yet. Follow the manual steps below when you are ready to deploy.

## 1. Platform Options
This repository includes `Procfile` (`web: gunicorn "app:create_app()"`) and `requirements.txt` (including `gunicorn>=23.0.0`), compatible with Python PaaS providers such as **Render**, **Railway**, or **PythonAnywhere**.

## 2. Production Configuration Rules
- **Never commit `.env` or `study_planner.db`.** Both are listed in `.gitignore`.
- **Required Environment Variables:**
  - `FLASK_SECRET_KEY`: Generate a strong random secret locally:
    ```powershell
    py -c "import secrets; print(secrets.token_hex(32))"
    ```
  - `STUDY_PLANNER_DB`: Optional path to persistent SQLite storage (e.g., `/var/data/study_planner.db` if using a mounted persistent disk).

## 3. Manual Deployment Steps (Example: Render Web Service)
1. Push `Task_23_Ship_an_App_with_AI_Help` to your GitHub repository.
2. Sign in to your hosting provider (e.g., Render) manually and choose **New Web Service**.
3. Set **Root Directory** to `Task_23_Ship_an_App_with_AI_Help`.
4. Set **Build Command** to `pip install -r requirements.txt`.
5. Set **Start Command** to `gunicorn "app:create_app()"`.
6. Add `FLASK_SECRET_KEY` in the platform's **Environment Variables** dashboard (do **not** paste it into Git).
7. Attach a persistent disk (or migrate `database.py` to managed PostgreSQL) if data must survive redeploys.
8. Deploy and verify `/register`, `/login`, and `/dashboard` over HTTPS.

## 4. Troubleshooting Guide
- **`RuntimeError: FLASK_SECRET_KEY environment variable must be set`:** You forgot to set `FLASK_SECRET_KEY` in `.env` (local) or hosting Environment Variables (production), or left the `.env.example` placeholder unchanged.
- **`403 Forbidden (Invalid or missing CSRF token)`:** Browser cookies were blocked or an old form tab expired; reload `/login` or `/dashboard` to get a fresh session token.
- **Tasks disappear after cloud redeploy:** Hosting container filesystems are ephemeral; mount a persistent disk for `STUDY_PLANNER_DB` or switch to PostgreSQL.
