# AI Decisions & Spec-Driven Reflection

## 1. Why the Specification Was Created First
Writing `SPECIFICATION.md`, `USER_STORIES.md`, and `DATA_MODEL.md` before generating Python code gave clear rules for database columns, valid priority/status values, date formatting, and HTTP error responses (`400` / `404`).

## 2. How AI Generated Code from the Specification
Using the written specification, AI scaffolded `database.py` (SQLite schema and CRUD functions), `app.py` (Flask routes), and `templates/index.html` + `static/style.css` (responsive UI).

## 3. Which Generated Features Did Not Match Initially
1. **Server-side date & priority validation:** HTML `<input type="date">` and `<select>` restrict normal browser inputs, but direct POST requests could still bypass browser controls unless validated in Python.
2. **Missing-task `404` handling:** Initial status-update and delete handlers redirected even when `task_id` did not exist.
3. **Empty-filter message:** When filtering `/?status=Completed` with zero completed tasks, the empty list needed a clear friendly message.

## 4. Corrections Made
- Added `validate_task_input()` in `app.py` to enforce title length, `VALID_PRIORITIES`, and `YYYY-MM-DD` date parsing on the server.
- Returned `cursor.rowcount > 0` from `update_task_status()` and `delete_task()` so missing IDs return `404`.
- Used `contextlib.closing()` in `database.py` so SQLite connections close immediately after every request on Windows.

## 5. What I Would Improve Next Time
- Add a due-date sort toggle (`ORDER BY due_date ASC`) alongside newest-first ordering.
- Add an edit route (`POST /tasks/<id>/edit`) to update task titles, descriptions, and due dates without deleting and re-creating a task.
