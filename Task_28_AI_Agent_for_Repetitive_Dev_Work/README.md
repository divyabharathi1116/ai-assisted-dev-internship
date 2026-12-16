Automate repetitive changelog drafting from Git commits using Python rules, optional AI wording polish, and mandatory human review.
This CLI tool reads commit history, groups entries into Features, Fixes, Documentation, and Maintenance, falls back cleanly when no AI key is set, and never commits or publishes automatically.

# Task 28 – AI-Assisted Changelog Generator

## Problem Statement
Manually scanning dozens of Git commits to write release notes is repetitive, while blindly pasting raw AI-generated changelogs risks inaccurate claims or leaked commit noise.

## Main Features
- Read commits from any local Git repository (`--repo`) or text file (`sample_commits.txt`).
- Group commits into **Features**, **Fixes**, **Documentation**, and **Maintenance**.
- Optional configurable AI API (`AI_API_KEY`, `AI_API_URL`, `AI_MODEL` via environment variables).
- Safe rule-based Python fallback clearly labelled `"not AI-generated"` when no API key is configured or when the API fails.
- Interactive human review (`approve`, `edit`, `reject`) before saving `output/CHANGELOG_REVIEWED.md`.

## Technology Stack
- Python 3.15.2, `requests`, `pytest`, `subprocess` (`git log`), `argparse`

## Folder Structure
```text
Task_28_AI_Agent_for_Repetitive_Dev_Work/
├── main.py
├── git_reader.py
├── changelog_generator.py
├── ai_service.py
├── review.py
├── sample_commits.txt
├── requirements.txt
├── .env.example
├── .gitignore
├── HOW_IT_WORKS.md
├── HUMAN_REVIEW_GUIDE.md
├── TIME_SAVING_ANALYSIS.md
├── AI_USAGE_LOG.md
├── output/
│   └── README.md
└── tests/
    ├── test_git_reader.py
    ├── test_changelog_generator.py
    └── test_review.py
```

## Installation & Windows PowerShell Run Commands
```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_28_AI_Agent_for_Repetitive_Dev_Work
py -m pip install -r requirements.txt
py main.py --file sample_commits.txt
```
Preview without interactive prompts:
```powershell
py main.py --file sample_commits.txt --no-interactive
```
Read commits from the parent Git repository:
```powershell
py main.py --repo .. --limit 10
```

## How to Test
```powershell
$env:PYTHONPATH="."; py -m pytest -v
```
**Observed Test Result:** `10 passed in 0.22s` (empty commit history, valid/unexpected commit formats, missing API key fallback, mocked API timeout fallback, and human approve/edit/reject).

## Sample Data & Screenshots
- Uses fictional sample commit history in `sample_commits.txt` (or read-only `git log`).
- Capture terminal screenshots of `py main.py` review prompts and `py -m pytest -v` using `Win + Shift + S`.

## AI Usage Disclosure & What I Verified Myself
- AI assisted with code scaffolding and test creation; all 10 `pytest` cases and `--no-interactive` CLI execution were verified locally ([AI_USAGE_LOG.md](AI_USAGE_LOG.md)).

## What I Learned
- Keeping deterministic Python grouping (`changelog_generator.py`) separate from optional AI calls (`ai_service.py`) keeps the tool useful even offline or without an API key.
- Human review prevents vague or exaggerated release notes from being saved.

## Limitations & Future Improvements
- **Limitations:** Simple prefix matching puts non-conventional commits into `Maintenance`; live AI enhancement was not called without an external key.
- **Future improvements:** Parse Conventional Commit scopes (`feat(auth):`) and compare two Git tags (`v1.0..v1.1`).
