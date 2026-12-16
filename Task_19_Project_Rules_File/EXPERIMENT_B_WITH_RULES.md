# Experiment B – Generating the Search Feature With `AGENTS.md`

## Prompt Given (With `AGENTS.md` Read First)
> "Read `AGENTS.md` and follow every rule in it. Add a feature to search tasks by task name. Reject an empty search term and display a friendly message when no task matches."

## Generated & Implemented Code (`task_manager.py`, `main.py`, `test_task_manager.py`)
Following `AGENTS.md`:
1. Added `validate_search_query(query)` and `search_tasks(tasks, query)` inside `task_manager.py` with clear names (`cleaned_query`, `query`) and docstrings.
2. Reused `format_tasks(matches, empty_message="No matching tasks found.")` inside `main.py` option `4` instead of duplicating display logic or printing raw dicts.
3. Added three targeted `unittest` methods in `test_task_manager.py`:
   - `test_5_search_existing_task`
   - `test_6_search_missing_task`
   - `test_7_search_empty_or_invalid_term`
4. Executed all checks in PowerShell:
   - `py -B -m py_compile main.py task_manager.py test_task_manager.py` → Exit code `0`
   - `py -B -m unittest test_task_manager.py -v` → `Ran 7 tests in 0.001s — OK`
   - `py -B main.py` interactive run → Verified `"Error: Search term cannot be empty."`, `"1. [Completed] Study Python Loops"`, and `"No matching tasks found."`.

## Review Notes on Experiment B
- Followed every rule in `AGENTS.md`: standard library only, small single-purpose functions, consistent formatting, tests for valid/empty/missing search cases, and zero edits outside `Task_19_Project_Rules_File`.
