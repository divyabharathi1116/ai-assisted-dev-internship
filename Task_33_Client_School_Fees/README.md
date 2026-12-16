Reduces late school fee payments and manual receipt delays across 1,800 students using mock UPI previews, same-day receipts, and basic-phone parent notices.

This prototype lets school administrators import term fee accounts with masked guardian contacts, generate simulated UPI links and printable/SMS reminders, issue instant receipts, and export CSV ledgers. For business context, cost formulas, privacy safeguards, and execution steps, see [problem.md](problem.md), [proposal.md](proposal.md), [PRIVACY_AND_CONSENT.md](PRIVACY_AND_CONSENT.md), and [app/README.md](app/README.md).

# Task 33 – Client Case Study: 1,800-Student School Fee Collection & Notice System

## Key Documents
- **[problem.md](problem.md)** – Client operational bottlenecks (`22%` late payments, `3 days/term` manual receipts) and honest cost formulas.
- **[proposal.md](proposal.md)** – 4-week plan, INR estimate, `< 8%` late-fee target, same-day receipts, 3 risks & mitigations.
- **[PRIVACY_AND_CONSENT.md](PRIVACY_AND_CONSENT.md)** – Children's data minimisation rules and formal legal/security review notice.
- **[app/README.md](app/README.md)** – Setup, PowerShell run commands, and test commands.
- **[USER_STORIES.md](USER_STORIES.md)**, **[DATA_MODEL.md](DATA_MODEL.md)**, **[SYSTEM_DESIGN.md](SYSTEM_DESIGN.md)**
- **[DESIGN_DECISIONS.md](DESIGN_DECISIONS.md)** – Two architectural choices & trade-offs.
- **[TEST_RESULTS.md](TEST_RESULTS.md)**, **[AI_USAGE_AND_VERIFICATION.md](AI_USAGE_AND_VERIFICATION.md)**, **[screenshots/README.md](screenshots/README.md)**

## Setup & Test Commands (Windows PowerShell)
```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_33_Client_School_Fees\app
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
py app.py
```
Run tests:
```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_33_Client_School_Fees\app
$env:PYTHONPATH="."
py -B -m pytest -v -p no:cacheprovider
```

## AI Usage & Verification
- **AI Assistance:** Structured modular Flask fee, receipt, and notice services plus CSS/HTML views.
- **Manual Verification:** Confirmed zero invented total school fee/INR loss numbers (replaced with explicit school-supplied formula), verified automatic guardian phone masking (`XXXXXX3210`), verified simulated-only UPI disclaimers, and ran `pytest` (`2 passed in 0.30s`).

## Limitations & Future Improvements
- UPI payment URIs and receipt IDs are local simulations rather than live RBI/NPCI payment gateway webhooks; real school rollout requires verified gateway keys, guardian consent logs, and legal review.
- Future additions: regional language notice translation and multi-term installment splits.

## What I Learned
- When school financial data is incomplete, providing a clear cost formula is far more trustworthy than inventing rupee loss estimates.
- Supporting basic-phone SMS text and printable fee slips keeps digital solutions inclusive for parents without smartphones.
