Tracks foundry heat batches and field warranty claims for a Coimbatore pump maker experiencing outlet casting cracks after 8–10 months.

This web application links returned pump warranty claims to foundry heat numbers, pattern/fixture codes, defect zones, and validated crack photos while summarizing recurring 8–10 month outlet failures. For engineering constraints, targets, and run steps, see [problem.md](problem.md), [proposal.md](proposal.md), [FAILURE_ANALYSIS_GUIDE.md](FAILURE_ANALYSIS_GUIDE.md), and [app/README.md](app/README.md).

# Task 35 – Client Case Study: Pump Casting Failure & Warranty Tracker

## Key Documents
- **[problem.md](problem.md)** – Root business problem (`₹6,00,000/year` warranty cost, outlet cracks at 8–10 months, existing pattern/fixture constraints).
- **[proposal.md](proposal.md)** – 4-week build plan, INR estimate, proposed 12-month field targets, and 3 risks & mitigations.
- **[FAILURE_ANALYSIS_GUIDE.md](FAILURE_ANALYSIS_GUIDE.md)** – Safe defect photo rules, foundry root-cause checklist, and explicit non-certification disclaimer.
- **[app/README.md](app/README.md)** – Setup, PowerShell run commands, and test commands.
- **[USER_STORIES.md](USER_STORIES.md)**, **[DATA_MODEL.md](DATA_MODEL.md)**, **[SYSTEM_DESIGN.md](SYSTEM_DESIGN.md)**
- **[DESIGN_DECISIONS.md](DESIGN_DECISIONS.md)** – Two architectural trade-offs.
- **[TEST_RESULTS.md](TEST_RESULTS.md)**, **[AI_USAGE_AND_VERIFICATION.md](AI_USAGE_AND_VERIFICATION.md)**, **[screenshots/README.md](screenshots/README.md)**

## Setup & Test Commands (Windows PowerShell)
```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_35_Client_Casting_Failure\app
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
py app.py
```
Run tests:
```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_35_Client_Casting_Failure\app
$env:PYTHONPATH="."
py -B -m pytest -v -p no:cacheprovider
```

## AI Usage & Verification
- **AI Assistance:** Structured batch-to-claim relational schema, magic-byte file upload validation, and weekly pattern summary tables.
- **Manual Verification:** Confirmed `₹6,00,000 / 12 = ₹50,000` average/month is explicitly documented as an annual average (not proof every month is identical), verified `.html`/`.exe`/spoofed PNG/oversized uploads fail safely with HTTP `400`, verified non-safety-certification wording, and ran `pytest` (`3 passed in 0.26s`).

## Limitations & Future Improvements
- Tracking defects in software helps QA engineers spot bad patterns/heats early, but a **12-month zero-crack field trial** extends beyond the 4-week software delivery window and requires real physical pump runtime.
- Future additions: photo thumbnail viewer route with strict Content-Security headers and foundry spectrometer alloy log import.

## What I Learned
- File upload security requires checking actual magic header bytes (`\x89PNG...` / `\xff\xd8\xff`) and generating random UUID filenames—never trusting filename extensions alone.
- Separating software delivery timelines (4 weeks) from long physical durability validation (12 months) prevents misleading client promises.
