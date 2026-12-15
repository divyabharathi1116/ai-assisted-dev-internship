Done: Developed a specification-driven Student Task Planner using Python, Flask and SQLite, then reviewed and corrected the AI-generated implementation.

# Student Task Planner

## Overview
A specification-driven web application built with **Python**, **Flask**, **SQLite**, **HTML**, and **CSS**. The project starts with clear specifications (`SPECIFICATION.md`, `USER_STORIES.md`, `DATA_MODEL.md`), implements the Student Task Planner, verifies every route with automated tests, and documents all specification mismatches and fixes in `SPEC_COMPLIANCE_REVIEW.md`.

## Features
- Add student tasks with title, optional description, priority (`Low`, `Medium`, `High`), and optional due date (`YYYY-MM-DD`).
- Display all saved tasks with priority and status badges and creation timestamps.
- Update task status (`Pending`, `In Progress`, `Completed`).
- Delete tasks by ID.
- Filter tasks by status (`All`, `Pending`, `In Progress`, `Completed`).
- Reject empty task titles, invalid priorities, and malformed due dates with clear error messages.
- Display a friendly empty-state message when no tasks exist or match the filter.

## Setup Instructions
- **Python 3** (verified on **Python 3.15.2**)
- **Flask** (`flask>=3.1.0`)

1. Navigate to the project folder and install Flask:
   ```powershell
   cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_14_Spec_Driven_Development
   py -m pip install -r requirements.txt
   ```

## Execution Commands
Start the Flask development server:
```powershell
py app.py
```
Then open `http://127.0.0.1:5000` in your browser. (`tasks.db` is created automatically on startup.)

### Run Automated Tests
```powershell
py app.py --test
```

## Screenshots
To capture real screenshots of the Student Task Planner:
1. Start the app with `py app.py` and open `http://127.0.0.1:5000`.
2. Add 2–3 sample tasks with different priorities (`High`, `Medium`, `Low`), update one to `Completed`, and test the status filter.
3. Capture the browser window using `Win + Shift + S` and save your screenshots locally (or inside a `screenshots/` folder before reviewing).

## What I Learned
- **Specifications prevent guesswork:** Defining `DATA_MODEL.md` and `SPECIFICATION.md` first made it immediately obvious when server-side validation or `404` checks were missing.
- **Compliance reviews catch silent gaps:** Checking every requirement row-by-row in `SPEC_COMPLIANCE_REVIEW.md` surfaced gaps that browser-only testing would miss.
- **Automated `test_client()` tests are fast and reliable:** All 7 Flask route and validation tests run in under a second against an isolated temporary SQLite database.
