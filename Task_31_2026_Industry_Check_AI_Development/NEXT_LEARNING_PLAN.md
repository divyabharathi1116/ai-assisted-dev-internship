# Next Learning Plan (4-Week Post-Internship Roadmap)

Based strictly on the gaps revealed by our `2026-12-16` job scan:

## Week 1 – GitHub Actions CI/CD
- Add a `.github/workflows/ci.yml` pipeline to a personal branch running `pytest` and `node --test` on every push.
- Verify intentional test failure blocks merge cleanly.

## Week 2 – Docker Basics
- Package the Task 30 Flask Capstone inside a `Dockerfile` (`python:3.12-slim` or `3.15` when available).
- Run locally, verify `/advisor` works in container, and mount a volume for SQLite persistence.

## Week 3 – PostgreSQL Migration Basics
- Migrate a small Flask app from SQLite to PostgreSQL using Docker Compose and environment variables.

## Week 4 – Cloud Deployment & AppSec Checklist
- Deploy a small demo service with `HTTPS`, `.env` secrets management, and automated CI checks before applying to fresher/junior roles.
