# Skills Gap Analysis (Tasks 1–30 vs. 2026 Market)

## 1. Skills Truly Practiced in Tasks 1–30
| Skill Area | Evidence in This Repository |
| --- | --- |
| Python programming & debugging | Tasks 1–12, 14–16, 19–21, 23–30 |
| Flask web routes & templates | Tasks 14, 21, 23, 29, 30 |
| SQL & SQLite schema design | Tasks 11, 14, 15, 23, 30 |
| Automated tests (`unittest` / `pytest`) | Tasks 5, 8, 19, 21, 23, 28, 29, 30 |
| AI coding workflows & `AGENTS.md` | Task 19 (`AGENTS.md`), Task 18 (code review), Task 27 (Open-source AI policy) |
| Git commits, branches & PR descriptions | Tasks 4, 12, 27, 28 |

## 2. Unpracticed Industry Skills Identified in 2026 Listings
| Skill Gap | Frequency | Risk if Ignored | First Actionable Step |
| --- | --- | --- | --- |
| CI/CD (GitHub Actions / GitLab CI) | 3 / 5 | Code works locally but lacks automated PR verification | Practice `.github/workflows/ci.yml` on sample repo |
| Cloud Deployment (AWS / GCP / Azure) | 3 / 5 | Projects stay on `127.0.0.1` instead of real URLs | Learn container + managed cloud free-tier basics |
| Docker & Kubernetes | 2 / 5 | Hard to reproduce environments across teams | Containerize a small Flask or Node service |
| Managed SQL / NoSQL (Postgres, MongoDB, Snowflake) | 2 / 5 | SQLite doesn't cover multi-user cloud concurrency | Practice PostgreSQL or MongoDB CRUD locally |
| Infrastructure as Code (Terraform) & Java | 2 / 5 | Enterprise & platform teams expect IaC / typed OOP | Prioritize after CI/CD and Docker fundamentals |
