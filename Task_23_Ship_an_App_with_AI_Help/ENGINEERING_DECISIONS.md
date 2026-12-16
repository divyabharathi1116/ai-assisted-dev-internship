# Engineering Decisions & Trade-Offs

## Decision 1: Choosing Flask Instead of FastAPI or Django
- **Decision:** Used **Flask** with server-rendered Jinja2 templates (`templates/`).
- **Alternatives Considered:** FastAPI (great for JSON APIs, requires a separate frontend or extra template wiring) or Django (full-featured batteries-included framework, heavier project boilerplate for a small beginner planner).
- **Trade-Off:** Flask keeps authentication, CSRF checks, HTML rendering, and SQLite CRUD simple in 4 small Python files, at the cost of writing validation and CSRF helpers explicitly rather than getting Django's built-in admin/ORM.

## Decision 2: Choosing SQLite Instead of PostgreSQL
- **Decision:** Used **SQLite** (`study_planner.db`) for local development and isolated temporary `.db` files in `pytest`.
- **Alternatives Considered:** PostgreSQL (ideal for multi-instance cloud hosting and high concurrent writes).
- **Trade-Off:** SQLite needs zero external database server installation, making onboarding effortless for beginners. However, on ephemeral cloud hosts (such as Render/Railway free tiers without persistent disks), local SQLite files reset on redeploy—documented in `DEPLOYMENT_GUIDE.md` so PostgreSQL can replace `database.py` later for production scale.
