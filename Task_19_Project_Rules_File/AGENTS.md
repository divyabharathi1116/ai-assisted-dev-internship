# AGENTS.md – Project Rules for Student Task Manager

This file defines the mandatory project context, coding conventions, testing requirements, and strict boundaries that any AI coding agent must follow when working inside `Task_19_Project_Rules_File`.

---

## 1. Project Information
- **Project Name:** Student Task Manager
- **Purpose:** A simple, beginner-friendly command-line application for adding, listing, completing, and searching student tasks.
- **Language:** Python 3 (verified on Python 3.15.2).
- **Dependencies:** Standard library only (`unittest`, `sys`). Do not add third-party packages.
- **Folder Structure:**
  - `main.py` — Interactive CLI menu and user-input loop.
  - `task_manager.py` — Core task operations (`add_task`, `get_all_tasks`, `complete_task`, `search_tasks`, `validate_task_title`, `format_tasks`).
  - `test_task_manager.py` — Unit tests using Python's built-in `unittest` module.
  - `README.md`, `AGENTS.md`, `requirements.txt`, and experiment documentation files.

---

## 2. Commands (Windows PowerShell)
- **Run the application:**
  ```powershell
  py main.py
  ```
- **Run all unit tests:**
  ```powershell
  py -m unittest test_task_manager.py -v
  ```
- **Check Python syntax:**
  ```powershell
  py -B -m py_compile main.py task_manager.py test_task_manager.py
  ```

---

## 3. Coding Style
- Use clear, meaningful variable and function names (for example, `task_title`, `matching_tasks`, `validate_task_title`).
- Keep functions small and focused on one responsibility.
- Write simple, beginner-friendly Python without unnecessary abstractions or external frameworks.
- Add brief comments only when explaining *why* something is done, and write concise docstrings on public functions.
- Follow consistent PEP 8 formatting (4-space indentation, clear blank lines between functions).

---

## 4. Testing Rules
Every feature or bug fix must include `unittest` coverage in `test_task_manager.py`:
- Test valid input (adding, displaying, completing, and searching tasks).
- Test empty input (rejecting blank task titles and blank search terms with `ValueError`).
- Test invalid input (invalid task IDs, non-string titles/queries, non-existent task IDs).
- Test task completion (status updates from `Pending` to `Completed`).
- Run `py -m unittest test_task_manager.py -v` after every code change and verify all tests pass.

---

## 5. Things the AI Agent Must Never Do
- **Never** modify unrelated files outside `Task_19_Project_Rules_File`.
- **Never** delete existing project files.
- **Never** introduce unnecessary third-party dependencies.
- **Never** hardcode passwords, API keys, tokens, or secrets.
- **Never** remove validation checks or weaken tests just to make tests pass.
- **Never** claim tests pass without actually executing them and observing the output.
- **Never** change the project folder structure without explicit user permission.
