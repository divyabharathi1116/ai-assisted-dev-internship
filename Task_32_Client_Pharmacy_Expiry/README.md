Tracks medicine batch expiries, inter-store stock transfers, and cold-chain alerts across five retail pharmacy branches.

This client solution replaces manual shelf checks and spreadsheets with CSV batch imports, expiry risk buckets, transfer workflows, and simulated `2–8 °C` fridge alerts. For full business context, delivery scope, and setup steps, see [problem.md](problem.md), [proposal.md](proposal.md), and [app/README.md](app/README.md).

# Task 32 – Client Case Study: 5-Store Pharmacy Expiry & Cold-Chain Tracker

## Key Documents
- **[problem.md](problem.md)** – Root causes of the client's `₹1,20,000/month` expiry losses and cold-chain risk.
- **[proposal.md](proposal.md)** – 4-week build plan, INR cost estimate, 3 risks & mitigations, and 3-month measurement method.
- **[app/README.md](app/README.md)** – Application setup and Windows PowerShell run/test commands.
- **[USER_STORIES.md](USER_STORIES.md)**, **[DATA_MODEL.md](DATA_MODEL.md)**, **[SYSTEM_DESIGN.md](SYSTEM_DESIGN.md)**
- **[DESIGN_DECISIONS.md](DESIGN_DECISIONS.md)** – Two key architectural trade-offs.
- **[TEST_RESULTS.md](TEST_RESULTS.md)**, **[AI_USAGE_AND_VERIFICATION.md](AI_USAGE_AND_VERIFICATION.md)**, **[screenshots/README.md](screenshots/README.md)**

## Setup & Test Commands (Windows PowerShell)
```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_32_Client_Pharmacy_Expiry\app
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
py app.py
```
Run tests:
```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_32_Client_Pharmacy_Expiry\app
$env:PYTHONPATH="."
py -B -m pytest -v -p no:cacheprovider
```

## AI Usage & Verification
- **AI Assistance:** Drafted SQLite schema, CSV validation logic, transfer transaction queries, and responsive Flask templates.
- **Manual Verification:** Verified that `₹80,000` one-time historical fridge loss is never added to the `₹1,20,000` monthly expiry baseline; confirmed CSV duplicate skipping, invalid date errors, fridge `2–8 °C` bounds, inter-store transfers, and `pytest` (`3 passed in 0.34s`).

## Limitations & Future Improvements
- Cold-chain fridge logs and WhatsApp alerts are simulated software workflows in this prototype rather than live IoT sensor hardware or WhatsApp Business API billing integration.
- Future phase: integrate barcode scanner POS exports and scheduled daily digest jobs.

## What I Learned
- Keeping stock transfers atomic inside a single SQLite commit prevents inventory mismatches between branches.
- Validating client baseline metrics honestly avoids double-counting one-time losses as recurring monthly savings.
