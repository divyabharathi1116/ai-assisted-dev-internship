# Task 5 – Debug with AI Properly

## Introduction
This folder contains my Task 5 assignment for the **AI-Assisted Development Internship** (`ai-assisted-dev-internship`). It demonstrates how to identify, analyze, fix, and verify three common categories of Python bugs with AI assistance rather than blindly accepting code changes.

## Objective
Find and fix three different Python bugs—a **syntax error**, a **logic error**, and a **runtime error**—by documenting each error message, evaluating the AI-generated suggestion, applying the fix, and verifying the corrected output.

## Files in This Folder
- `bug1_syntax_error.py` — Demonstrates and fixes a missing colon (`SyntaxError`).
- `bug2_logic_error.py` — Demonstrates and fixes an operator-precedence bug in an average calculation.
- `bug3_runtime_error.py` — Demonstrates and fixes a `ZeroDivisionError` when averaging an empty list.
- `DEBUGGING_REPORT.md` — Detailed report with original buggy code, observed errors, expected outputs, AI suggestions, evaluation, fixes, and test results.
- `README.md` — Overview of the task, debugging process, and final results.

## Description of the Three Bugs
1. **Syntax Error (`bug1_syntax_error.py`):**
   - **Bug:** `if score >= 50` was missing a trailing colon (`:`), causing `SyntaxError: expected ':'`.
   - **Fix:** Added the missing `:` (`if score >= 50:`) and verified both `"Pass"` (`78`) and `"Fail"` (`42`) outputs.
2. **Logic Error (`bug2_logic_error.py`):**
   - **Bug:** `mark1 + mark2 + mark3 / 3` ran without crashing, but operator precedence caused only `mark3` to be divided by `3`, returning `203.33` instead of `90.00` for `[80, 90, 100]`.
   - **Fix:** Added parentheses around the numerator: `(mark1 + mark2 + mark3) / 3`.
3. **Runtime Error (`bug3_runtime_error.py`):**
   - **Bug:** `sum(marks) / len(marks)` crashed with `ZeroDivisionError: division by zero` when given an empty list `[]`.
   - **Fix:** Added an empty-list check (`if len(marks) == 0: return None`) and handled `None` cleanly when displaying results.

## AI Debugging Process
1. **Reproduce first:** Ran each buggy Python script using Python 3.15.2 to observe the exact error message or incorrect output.
2. **Ask AI for diagnosis:** Shared the buggy code and error output to get a proposed fix and explanation.
3. **Evaluate the suggestion:** Checked *why* the AI suggestion worked (Python syntax rules, operator precedence, and avoiding `0` as a misleading average for an empty list).
4. **Apply and verify:** Updated each file with the fix and re-ran all three scripts to confirm clean execution and expected outputs.

## How to Run the Fixed Scripts
From inside `D:\INTERNSHIP\ai-assisted-dev-internship\task-5-debug-with-ai`:

```powershell
py bug1_syntax_error.py
py bug2_logic_error.py
py bug3_runtime_error.py
```

## Final Results (Verified on Python 3.15.2)
All three programs ran cleanly with exit code `0`:
- `bug1_syntax_error.py` → `Score: 78 -> Result: Pass` and `Score: 42 -> Result: Fail`
- `bug2_logic_error.py` → `Marks: 80, 90, 100 -> Average: 90.00`
- `bug3_runtime_error.py` → `Class 1 average: 90.0` and `Class 2 average: No marks available (empty list handled safely).`

Full details for every bug are recorded in [DEBUGGING_REPORT.md](DEBUGGING_REPORT.md).
