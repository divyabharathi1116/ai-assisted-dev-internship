Prepare a real, policy-compliant open-source contribution to an existing Python GitHub repository with AI assistance.
This folder documents project research, AI policy checks, issue analysis, contribution steps, and a draft pull request for `weecology/DeepForest#797`.

# Task 27 – Contribute to Open Source with AI

## Problem Statement
Contributing to an unfamiliar open-source repository requires understanding its codebase, licence, contributor workflow, and AI-use rules before editing code or opening a pull request.

## Selected Open-Source Project & Proposed Contribution
- **Project:** [`weecology/DeepForest`](https://github.com/weecology/DeepForest) (MIT License)
- **Target Issue:** [Issue #797](https://github.com/weecology/DeepForest/issues/797) — *`main.deepforest.predict_file should be able to take in a dataframe, not just a csv file.`*
- **Submitted PR URL:** `[INSERT REAL PR URL AFTER SUBMITTING]` *(Not yet submitted automatically; ready for your manual fork and PR).*

## Main Features / Deliverables in This Folder
- [OPEN_SOURCE_PROJECT_RESEARCH.md](OPEN_SOURCE_PROJECT_RESEARCH.md) — Repo overview, licence, and inspected files.
- [AI_POLICY_AND_CONTRIBUTING_RULES.md](AI_POLICY_AND_CONTRIBUTING_RULES.md) — DeepForest's `CONTRIBUTING.md` and explicit AI-Assisted Contributions Policy.
- [ISSUE_ANALYSIS.md](ISSUE_ANALYSIS.md) — Breakdown of `predict_file()` in `src/deepforest/main.py`.
- [CONTRIBUTION_PLAN.md](CONTRIBUTION_PLAN.md) — Fork, branch, test, and PR submission steps.
- [PULL_REQUEST_DESCRIPTION.md](PULL_REQUEST_DESCRIPTION.md) — Ready-to-use PR template with AI disclosure and URL placeholder.
- [AI_ASSISTANCE_LOG.md](AI_ASSISTANCE_LOG.md) & [TEST_AND_VERIFICATION_RESULTS.md](TEST_AND_VERIFICATION_RESULTS.md).

## Technology Stack
- Git & GitHub, Python 3.11+, `uv`, `pytest`, `pre-commit` (`ruff`, `docformatter`)

## Folder Structure
```text
Task_27_Contribute_to_Open_Source_with_AI/
├── README.md
├── OPEN_SOURCE_PROJECT_RESEARCH.md
├── AI_POLICY_AND_CONTRIBUTING_RULES.md
├── ISSUE_ANALYSIS.md
├── CONTRIBUTION_PLAN.md
├── AI_ASSISTANCE_LOG.md
├── TEST_AND_VERIFICATION_RESULTS.md
├── PULL_REQUEST_DESCRIPTION.md
├── WHAT_I_LEARNED.md
└── screenshots/
    └── README.md
```

## Installation, Run & Verification Commands (In Your Local Fork)
```powershell
git clone https://github.com/<your-github-username>/DeepForest.git
cd DeepForest
git remote add upstream https://github.com/weecology/DeepForest.git
git checkout -b fix/issue-797-predict-file-dataframe
uv sync --all-extras --dev
uv run pytest -v
uv run pre-commit run --all-files
```

## Sample Data / Source & Screenshots
- Source data comes from the public `weecology/DeepForest` repository on GitHub (read-only inspection).
- See [screenshots/README.md](screenshots/README.md) for capturing real PR and test screenshots.

## AI Usage Disclosure & What I Verified Myself
- AI assisted with locating an active `good first issue`, summarizing `CONTRIBUTING.md`, and drafting documentation. I verified `LICENSE` (MIT), the explicit AI policy in `CONTRIBUTING.md`, and `predict_file()` in `src/deepforest/main.py` directly via GitHub.

## Two Design Choices & Trade-Offs
1. **Choosing `weecology/DeepForest` over repos without an AI policy:** Ensures AI-assisted contributions are explicitly permitted rather than risking rejection, at the cost of heavier ML dependencies (`uv` + PyTorch) when running the full test suite locally.
2. **Preparing a PR plan without auto-forking/auto-submitting:** Protects upstream maintainers from unreviewed automated PRs, requiring you to run local `pytest` and click **Create pull request** manually.

## What I Learned
- Reading `CONTRIBUTING.md` and `AGENTS.md` before writing code avoids formatting, dependency (`uv` vs `pip`), and AI-disclosure mistakes.

## Limitations & Future Improvements
- **Limitation:** Full local `DeepForest` tests were not executed yet because the repo has not been forked/cloned locally.
- **Future improvement:** Comment on Issue `#797` to confirm scope with maintainers, implement the DataFrame update + test in your fork, and insert the real PR link above.
