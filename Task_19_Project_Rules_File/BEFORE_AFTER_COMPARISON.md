# Before-and-After Comparison – Without vs. With `AGENTS.md`

| Criteria | Experiment A (Without `AGENTS.md`) | Experiment B (With `AGENTS.md`) |
|---|---|---|
| **Code structure** | Search logic placed inline inside `main()` | Separated into `validate_search_query()` and `search_tasks()` in `task_manager.py`, called by `main()` |
| **Naming and readability** | Short names (`term`, `t`), raw dictionary printing | Descriptive names (`cleaned_query`, `matches`), reuses `format_tasks()` |
| **Input validation** | UI-only `term == ""` check | Reusable `validate_search_query()` checking `isinstance(..., str)` and `.strip()` raising `ValueError` |
| **Error handling** | Printed ad-hoc message inline | Raises `ValueError` consistently, caught cleanly in `main()` |
| **Dependencies** | Standard library (same—neither added external packages) | Standard library only (explicitly enforced by `AGENTS.md`) |
| **Test coverage** | No unit tests generated | Added 3 search tests (`test_5`, `test_6`, `test_7`); all 7 tests ran and passed (`0.001s`) |
| **Rule compliance** | Missed test rules and modular structure | Followed all 5 sections of `AGENTS.md` |

## Differences That Did *Not* Occur
- Both approaches used Python's standard library and case-insensitive `.lower()` substring matching (`cleaned_query in task["title"].lower()`)—`AGENTS.md` did not change the search algorithm itself, only how cleanly it was structured, validated, and tested.
