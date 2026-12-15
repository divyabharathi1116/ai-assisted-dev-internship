A beginner-friendly Python expense tracker refactored step by step from messy 153-line code into clean, tested functions inside `ai-assisted-dev-internship`.

# Safe Code Refactoring

## Project Description
This project demonstrates how to safely refactor a working but poorly organized Python CLI application (`expense_tracker.py`) without altering its original behavior. Unit tests were written before refactoring and executed after each refactoring stage to prove every feature stayed intact.

## Features
- Add expenses with input validation (non-empty description, positive finite amount).
- Display all recorded expenses with item numbers and total summary.
- Calculate total expenses.
- Calculate average expenses.
- Find the highest recorded expense.
- Handle empty expense lists safely without crashing.
- Interactive 6-option CLI menu.

## Technologies
- **Python 3** (verified on **Python 3.15.2**)
- Python Standard Library (`unittest`, `math`, `io`, `contextlib`)
- **Git** (parent `ai-assisted-dev-internship` repository)

## Installation
No external packages are required. Make sure **Python 3** is installed, then open a terminal in the Task 8 folder:

```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\task-8-refactor-safely
```

## Run Instructions
Run the application from inside `task-8-refactor-safely`:

```powershell
py expense_tracker.py
```

*(If `python` is mapped on your system, you can also run `python expense_tracker.py`.)*

## Testing Instructions
Run the `unittest` suite from inside `task-8-refactor-safely`:

```powershell
py -m unittest discover -s tests -v
```

*(Or `python -m unittest discover -s tests -v` on systems where `python` is configured.)*

## Project Structure
```text
ai-assisted-dev-internship/
└── task-8-refactor-safely/
    ├── expense_tracker.py
    ├── tests/
    │   └── test_expense_tracker.py
    ├── REFACTORING_REPORT.md
    ├── README.md
    └── .gitignore
```

## Screenshots
To capture real screenshots of the tests and application on Windows:
1. Run `py -m unittest discover -s tests -v` in your terminal and press `Win + Shift + S` to capture the passing test output.
2. Run `py expense_tracker.py`, add sample expenses, view the totals/average/highest summary, and capture a screenshot of the terminal output.

## What I Learned
- **Tests first make refactoring safe:** Having passing unit tests before changing code proves nothing broke after each edit.
- **Small steps are easier to verify:** Refactoring calculations first and validation second keeps each change focused and easy to debug.
- **Clean functions reduce duplication:** Reusing `validate_expense()` and `calculate_total()` removed repeated loops and reduced the script from 153 to 126 lines while improving clarity.
