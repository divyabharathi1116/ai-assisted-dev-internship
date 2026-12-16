Replaces 12 disconnected college placement spreadsheets across 900 final-year students with staff-verified records and transparent drive shortlisting.

This web application separates student skills/resume editing from Placement Staff academic verification, evaluates eligibility using transparent rule explanations, tracks drive attendance, and exports recruiter CSV shortlists. For client context, scope, fair-shortlisting rules, and setup steps, see [problem.md](problem.md), [proposal.md](proposal.md), [SHORTLISTING_RULES.md](SHORTLISTING_RULES.md), and [app/README.md](app/README.md).

# Task 34 – Client Case Study: 900-Student College Placement & Shortlisting Portal

## Key Documents
- **[problem.md](problem.md)** – Problems caused by 12 spreadsheets across 900 students and time/cost formulas (without invented salary numbers).
- **[proposal.md](proposal.md)** – 4-week plan, INR estimate, `< 10 minute` shortlisting target, and 3 risks & mitigations.
- **[SHORTLISTING_RULES.md](SHORTLISTING_RULES.md)** – Transparent eligibility rules, role verification boundaries, and excluded protected attributes.
- **[app/README.md](app/README.md)** – Setup, PowerShell run commands, and test commands.
- **[USER_STORIES.md](USER_STORIES.md)**, **[DATA_MODEL.md](DATA_MODEL.md)**, **[SYSTEM_DESIGN.md](SYSTEM_DESIGN.md)**
- **[DESIGN_DECISIONS.md](DESIGN_DECISIONS.md)** – Two architectural trade-offs.
- **[TEST_RESULTS.md](TEST_RESULTS.md)**, **[AI_USAGE_AND_VERIFICATION.md](AI_USAGE_AND_VERIFICATION.md)**, **[screenshots/README.md](screenshots/README.md)**

## Setup & Test Commands (Windows PowerShell)
```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_34_Client_College_Placement\app
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
py app.py
```
Run tests:
```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_34_Client_College_Placement\app
$env:PYTHONPATH="."
py -B -m pytest -v -p no:cacheprovider
```

## AI Usage & Verification
- **AI Assistance:** Helped structure modular student, verification, drive, and shortlist services plus Jinja templates.
- **Manual Verification:** Verified zero invented placement salary/rupee loss numbers; tested that student accounts cannot self-verify CGPA/backlogs (`PermissionError` / HTTP `403`); verified exact human-readable eligibility explanations and ran `pytest` (`3 passed in 0.37s`).

## Limitations & Future Improvements
- Role enforcement uses explicit actor-role boundary checks in `verification_service.py` ready to pair with institutional SSO/login sessions in production.
- Future additions: multi-round interview status (`Aptitude`, `Technical`, `HR`) and student opt-in notifications.

## What I Learned
- Enforcing business permissions on the backend (not merely hiding UI inputs) guarantees students cannot tamper with verification flags.
- Explainable rule checks build trust with students and recruiters far better than opaque black-box scoring.
