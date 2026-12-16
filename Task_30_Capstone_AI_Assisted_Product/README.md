Helps Class 12 students explore rule-based higher education and career pathways using Python, Flask, and SQLite.

This web application collects a student's stream, marks percentage, interest area, and budget to generate and store a step-by-step career roadmap. It also provides a filterable directory of verified free and government-supported learning portals.

# Student Career Roadmap Advisor (Task 30 – Capstone)

## Project Overview
Students finishing Class 12 often struggle to compare degree paths, entrance exams, and skill roadmaps across budgets. **Student Career Roadmap Advisor** gives beginner-friendly, transparent, **rule-based** education and career plans stored in SQLite so students can generate, save, and review checklists anytime.

> **Important Notice:** All recommendations in this app are **rule-based guidance only**, not guaranteed admission or employment outcomes. Students should verify eligibility and dates on official portals.

## Features
- Responsive Class 12 profile form (stream, marks percentage, career interest, and education budget)
- Server-side input validation with clear, accessible error messages
- Transparent rule-based recommendation engine (`career_engine.py`) with cross-disciplinary fallback
- Persistent storage of student profiles and generated roadmaps in SQLite (`database.py`)
- Interactive skill progress checklist and resource category filter in vanilla JavaScript (`static/script.js`)
- Automated unit and route tests (`pytest`)

## Technology Stack
- **Backend:** Python 3.15, Flask 3.1.3
- **Database:** SQLite3 (built-in Python `sqlite3`)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **Testing:** `pytest` 9.2.0

## Project Structure
```text
Task_30_Capstone_AI_Assisted_Product/
├── app.py
├── career_engine.py
├── database.py
├── requirements.txt
├── .env.example
├── .gitignore
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── student_form.html
│   ├── roadmap.html
│   └── resources.html
├── static/
│   ├── style.css
│   └── script.js
├── tests/
│   ├── test_app.py
│   └── test_career_engine.py
├── screenshots/
│   └── README.md
├── REQUIREMENTS.md
├── SYSTEM_ARCHITECTURE.md
├── DATABASE_DESIGN.md
├── DESIGN_DECISIONS.md
├── TEST_RESULTS.md
├── DEPLOYMENT_GUIDE.md
├── AI_USAGE_AND_VERIFICATION.md
└── README.md
```

## Setup and Run Commands (Windows PowerShell)
```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_30_Capstone_AI_Assisted_Product
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
py app.py
```
Then open `http://127.0.0.1:5000` in your browser.

## Test Commands (Windows PowerShell)
```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_30_Capstone_AI_Assisted_Product
$env:PYTHONPATH="."
py -B -m pytest -v -p no:cacheprovider
node --check static/script.js
```

## Key Design Decisions (Summary)
See [DESIGN_DECISIONS.md](DESIGN_DECISIONS.md) for full details:
1. **Deterministic rule-based recommendation engine over an external LLM API:** Guarantees zero API cost, offline reliability, and predictable testability, at the trade-off of narrower static pathway rules.
2. **Server-rendered Flask templates + SQLite over a React SPA + PostgreSQL:** Keeps the stack simple for a solo developer and beginner review, at the trade-off of full-page reloads on form submission.

## AI Usage & Verification
- **What AI helped with:** Structuring the Flask application factory, generating initial CSS responsive grid styles, drafting HTML templates, and creating initial pytest test cases.
- **What I verified myself:** Checked all pathway labels for non-guarantee wording, verified input edge cases (empty name, percentage `> 100`, non-numeric marks), confirmed SQLite foreign keys and parameterized queries, and executed all 9 automated tests (`9 passed in 0.25s`) plus JS syntax validation.

## Screenshots
See [screenshots/README.md](screenshots/README.md) for instructions on capturing real screenshots after starting the local server. No fake screenshots were generated.

## Limitations & Future Improvements
- **Current limitations:** Covers 6 curated `(stream, interest)` pairs plus a generic cross-disciplinary fallback; no multi-user login or live college cut-off sync.
- **Future improvements:** Add state-wise scholarship filtering, downloadable PDF summary export, and role-based counselor review notes.

## What I Learned
- How to separate validation, business rules (`career_engine.py`), persistence (`database.py`), and HTTP routing (`app.py`) cleanly in a Flask app.
- How to test Flask routes with temporary SQLite databases using `pytest` fixtures (`tmp_path`) without polluting project folders.
- Why rule-based systems need clear disclaimers so guidance is never mistaken for guaranteed admission advice.
