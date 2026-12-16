This project demonstrates how an AGENTS.md instructions file improves AI-assisted development.

# Task 19 – Project Rules File (`AGENTS.md`)

## Project Overview
A beginner-friendly **Student Task Manager** CLI application built with standard-library Python to demonstrate how an `AGENTS.md` project rules file guides an AI coding agent to write cleaner, better-tested, rule-compliant code.

## Technology Stack
- **Python 3** (verified on **Python 3.15.2**)
- Standard Library only (`unittest`) — see `requirements.txt`

## Project Structure
```text
Task_19_Project_Rules_File/
├── AGENTS.md
├── main.py
├── task_manager.py
├── test_task_manager.py
├── requirements.txt
├── EXPERIMENT_A_WITHOUT_RULES.md
├── EXPERIMENT_B_WITH_RULES.md
├── BEFORE_AFTER_COMPARISON.md
├── AI_AGENT_PROMPTS.md
├── WHAT_I_LEARNED.md
└── README.md
```

## Setup and Run Commands (Windows PowerShell)
1. Open the project folder:
   ```powershell
   cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_19_Project_Rules_File
   ```
2. Run the application:
   ```powershell
   py main.py
   ```
   *(Use `python main.py` if `python` is configured on your system.)*

## Test & Syntax Commands
```powershell
py -B -m py_compile main.py task_manager.py test_task_manager.py
py -m unittest test_task_manager.py -v
```
**Observed Test Result:** `Ran 7 tests in 0.001s — OK` (covers valid task addition, blank/invalid titles, display & empty state, task completion & invalid IDs, existing search, missing search, and empty search query).

## Explanation of `AGENTS.md`
`AGENTS.md` defines five clear sections for any AI agent working in this folder:
1. Project info & standard-library preference
2. Exact Windows PowerShell run, test, and syntax-check commands
3. Coding style (small functions, clear names, docstrings)
4. Mandatory `unittest` coverage rules
5. Strict boundaries ("Never" rules against unwanted dependencies, secrets, or touching unrelated files)

## Before-and-After Experiment & Comparison
- **Experiment A (`EXPERIMENT_A_WITHOUT_RULES.md`):** Without `AGENTS.md`, the unguided output placed search logic inline inside `main()`, printed raw dicts, and added no unit tests.
- **Experiment B (`EXPERIMENT_B_WITH_RULES.md`):** With `AGENTS.md`, the agent separated `validate_search_query()` and `search_tasks()` in `task_manager.py`, reused `format_tasks()`, and added 3 passing `unittest` tests (`test_5`–`test_7`).
- Full comparison table: [BEFORE_AFTER_COMPARISON.md](BEFORE_AFTER_COMPARISON.md).

## Screenshot Instructions
1. Run `py -m unittest test_task_manager.py -v` and capture the 7 passing tests using `Win + Shift + S`.
2. Run `py main.py`, add tasks, mark one completed, test searching with an empty term, matching term, and missing term, and capture the terminal session.

## What I Learned
- `AGENTS.md` turns vague prompts into consistent, modular, tested code.
- Explicit `"Never"` rules prevent unwanted third-party packages and unverified claims.

## What I Would Do Differently Next Time
- Test two separate AI tools or models on Experiment A vs. Experiment B to compare rule adherence across different models.

## Honest AI Usage Disclosure
- AI drafted `AGENTS.md`, `task_manager.py`, `main.py`, `test_task_manager.py`, and the documentation files. Every Python command, unit test (`7/7`), and interactive CLI flow was executed and verified directly on Python 3.15.2.
