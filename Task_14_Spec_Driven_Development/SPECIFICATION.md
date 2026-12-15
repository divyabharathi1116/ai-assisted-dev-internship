# Software Specification – Student Task Planner

## 1. Application Overview
The **Student Task Planner** is a beginner-friendly web application built with Python, Flask, SQLite, HTML, and CSS. It enables students to add study tasks, assign priorities and due dates, track completion status, filter tasks by status, and delete completed or unwanted tasks.

## 2. Project Objectives
1. Write a clear functional and technical specification before generating application code.
2. Build a working Flask + SQLite web app matching the specification.
3. Audit the generated code against every requirement in `SPEC_COMPLIANCE_REVIEW.md` and fix all mismatches.

## 3. Functional Requirements
1. **FR-1 Add Task:** Users can add a task with a required non-empty `title`, optional `description`, `priority` (`Low`, `Medium`, `High`), and optional `due_date` (`YYYY-MM-DD`). New tasks default to `status = "Pending"`.
2. **FR-2 Display All Tasks:** The main page (`/`) lists all saved tasks ordered cleanly, displaying title, description, priority, due date, status, and created date.
3. **FR-3 Update Task Status:** Users can update any task's status between `Pending`, `In Progress`, and `Completed`.
4. **FR-4 Delete Task:** Users can delete an existing task by ID.
5. **FR-5 Filter Tasks by Status:** Users can filter the task list via `/?status=All`, `/?status=Pending`, `/?status=In Progress`, or `/?status=Completed`.
6. **FR-6 Validate Inputs:** Empty or whitespace-only task titles must be rejected with a clear user-facing error message and HTTP `400` (or validation flash/banner on HTML form). Invalid priorities, statuses, or malformed due dates must also be rejected cleanly.
7. **FR-7 Friendly Empty State:** When no tasks exist (or no tasks match the active filter), show a clear friendly message instead of an empty table.

## 4. Non-Functional Requirements
- **NFR-1 Simplicity:** Clean, readable Python/Flask code suitable for beginners.
- **NFR-2 Security:** Parameterized SQLite queries (`?` placeholders) on all reads and writes; Jinja2 auto-escaping to prevent XSS; no hardcoded secrets.
- **NFR-3 Persistence:** SQLite database (`tasks.db`) initializes automatically on startup without manual SQL scripts.

## 5. Application Workflow
1. User opens `/` → `app.py` initializes SQLite table if missing, validates optional `status` query parameter, fetches matching tasks, and renders `templates/index.html`.
2. User submits `POST /tasks` → validates `title`, `priority`, and `due_date`; inserts into SQLite; redirects to `/` (or renders validation error with status `400`).
3. User submits `POST /tasks/<id>/status` → validates `status` against allowed values; updates task in SQLite; redirects to `/`.
4. User submits `POST /tasks/<id>/delete` → deletes task if ID exists; redirects to `/`.

## 6. Input and Output Requirements
- `title`: Required string, 1–120 characters after `.strip()`.
- `description`: Optional string, up to 500 characters.
- `priority`: One of `Low`, `Medium`, `High` (default `Medium`).
- `due_date`: Optional `YYYY-MM-DD` date string (validated with `datetime.strptime`).
- `status`: One of `Pending`, `In Progress`, `Completed` (default `Pending`).

## 7. Error Handling
- Invalid form fields return HTTP `400` and render a clear error banner in the UI without crashing or losing the page layout.
- Non-existent task IDs on update/delete return HTTP `404` cleanly.
- Database errors are caught and reported safely without exposing SQLite tracebacks.

## 8. Acceptance Criteria
- All 9 application features work end-to-end in Flask and pass automated `app.test_client()` tests.
- Every specification mismatch discovered during review is documented and fixed in `SPEC_COMPLIANCE_REVIEW.md`.
