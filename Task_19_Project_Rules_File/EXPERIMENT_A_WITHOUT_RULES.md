# Experiment A – Generating the Search Feature Without `AGENTS.md`

## Prompt Given (No `AGENTS.md` Rules Provided)
> "Add a feature to the Student Task Manager to search tasks by task name. Reject an empty search term and display a friendly message when no task matches."

## Observed Unguided Output Pattern (Before Applying `AGENTS.md`)
Without `AGENTS.md`, a generic AI coding response typically produces a quick inline snippet inside `main.py` rather than matching the project's modular architecture and testing rules:

```python
# Unguided inline snippet (not added to production files)
elif choice == "4":
    term = input("Search: ").strip().lower()
    if term == "":
        print("Empty search!")
    else:
        found = [t for t in tasks if term in t["title"].lower()]
        if not found:
            print("No tasks found.")
        else:
            for t in found:
                print(t)
```

## Review Notes on Experiment A
- **Code structure:** Put search logic directly inside the CLI `main()` loop instead of `task_manager.py`, making it impossible to unit-test cleanly without mocking `input()`.
- **Naming & readability:** Used short variable names (`term`, `t`, `found`) and printed raw Python dicts (`print(t)`).
- **Input validation:** Checked `term == ""` only in the UI loop; did not protect a reusable function against non-string (`None`) inputs.
- **Test coverage:** No `unittest` tests were added in `test_task_manager.py` because no testing rules were supplied.
- **Commands / Dependencies:** Did not introduce external dependencies in this simple prompt, though some unguided suggestions recommend third-party packages like `tabulate` or `pytest` without checking `AGENTS.md`.
