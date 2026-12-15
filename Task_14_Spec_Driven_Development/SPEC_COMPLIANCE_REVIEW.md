# Specification Compliance Review – Student Task Planner

This review compares the generated Flask + SQLite implementation (`app.py`, `database.py`, `templates/index.html`) against every requirement in `SPECIFICATION.md` and documents the corrections applied.

| Specification Requirement | Generated Implementation | Match or Mismatch | Correction Made | Final Status |
|---|---|---|---|---|
| **FR-1 Add Task** (`title`, `description`, `priority`, `due_date`, default `Pending`) | `POST /tasks` calls `validate_task_input()` and `add_task()` | Match | None needed | Compliant |
| **FR-2 Display All Tasks** (title, description, priority, due date, status, created date) | `GET /` renders all 6 fields inside `templates/index.html` | Match | None needed | Compliant |
| **FR-3 Update Task Status** (`Pending`, `In Progress`, `Completed`) | `POST /tasks/<id>/status` initially lacked `404` handling for missing task IDs | Mismatch | Updated `update_task_status()` to return `cursor.rowcount > 0` and return HTTP `404` if missing | Compliant |
| **FR-4 Delete Task** | `POST /tasks/<id>/delete` deletes by ID and returns `404` if missing | Match | Added `cursor.rowcount > 0` check in `delete_task()` | Compliant |
| **FR-5 Filter Tasks by Status** (`All`, `Pending`, `In Progress`, `Completed`) | Initial draft used hardcoded string check without resetting unknown query params | Mismatch | Validated `status` query param against `VALID_STATUSES` with safe fallback to `All` | Compliant |
| **FR-6 Validate Inputs** (blank title, invalid priority, malformed `YYYY-MM-DD` due date) | Initial draft only checked `title.strip()`; HTML `<input type="date">` alone can be bypassed | Mismatch | Added server-side `validate_task_input()` checking title length, `VALID_PRIORITIES`, and `datetime.strptime(..., "%Y-%m-%d")` returning HTTP `400` | Compliant |
| **FR-7 Friendly Empty State** | Initial template showed an empty `<ul>` when no tasks matched a filter | Mismatch | Added `{% if tasks %} ... {% else %}` friendly empty-state message in `templates/index.html` | Compliant |
| **NFR-2 & NFR-3 Security & Persistence** | Parameterized SQLite queries (`?`) + `contextlib.closing()` so connections close cleanly on Windows | Match | Switched `with sqlite3.connect(...)` to `with closing(_connect(...))` for clean file locking | Compliant |
