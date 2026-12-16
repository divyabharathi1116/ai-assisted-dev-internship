Investigate and fix a simulated production-like incident in a Flask Student Registration API using structured logs, AI debugging review, and regression tests.
This practice project demonstrates reproducing `500` crashes and duplicate-email bugs from real logs, evaluating AI suggestions, fixing root causes, and writing a post-incident report.

# Task 29 – Debugging a Production-Like Incident

## Problem Statement
In production-like APIs, missing null/type checks, case-sensitive duplicate checks, and overly broad exception handlers (`LookupError` catching `KeyError`) can cause `500` errors and bad HTTP status codes.

## Main Features
- Flask endpoints: `GET /health`, `GET /students`, `POST /register`.
- Timestamped structured logging (`logger_config.py`) without exposing sensitive fields.
- Input type/format validation, case-insensitive duplicate protection (`DuplicateStudentError`), and safe `500` error responses.
- 14 automated `pytest` unit and regression tests.

## Technology Stack
- Python 3.15.2, Flask, Pytest, Python `logging`

## Folder Structure
```text
Task_29_Debugging_Production_Like_Incident/
├── app.py
├── student_service.py
├── logger_config.py
├── requirements.txt
├── .env.example
├── .gitignore
├── INCIDENT_SCENARIO.md
├── BUG_REPRODUCTION.md
├── LOG_ANALYSIS.md
├── AI_DEBUGGING_LOG.md
├── POST_INCIDENT_REPORT.md
├── PREVENTION_PLAN.md
├── logs/
│   └── README.md
└── tests/
    ├── test_app.py
    └── test_student_service.py
```

## Installation & Windows PowerShell Run Commands
```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_29_Debugging_Production_Like_Incident
py -m pip install -r requirements.txt
py app.py
```

## How to Test
```powershell
$env:PYTHONPATH="."; py -m pytest -v
```
**Observed Test Result:** `14 passed in 0.17s`

## Sample Data & Screenshots
- Uses fictional student payloads (`Aarav`, `Meera`, `aarav@example.edu`).
- Capture screenshots of `py -m pytest -v` and log lines (`logs/app.log`) with `Win + Shift + S`.

## AI Usage Disclosure & What I Verified Myself
- AI assisted with drafting debugging ideas; I reproduced the original `AttributeError`, `TypeError`, and `KeyError`/`LookupError` bugs directly, rejected overly broad `except Exception` suggestions, and verified all 14 `pytest` tests passed after fixing.

## What I Learned
- Catching `LookupError` accidentally catches `KeyError` (missing JSON fields); custom exceptions prevent misclassified HTTP status codes.

## Limitations & Future Improvements
- **Limitations:** Uses in-memory storage (resets on restart) for focused debugging practice.
- **Future improvements:** Back `StudentService` with SQLite `UNIQUE` constraints and add request correlation IDs to logs.
