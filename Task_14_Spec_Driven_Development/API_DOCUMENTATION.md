# API & Route Documentation – Student Task Planner

Application Framework: **Flask** (`app.py`)  
Database: **SQLite** (`database.py`)

---

## Routes

### 1. `GET /`
Displays all tasks or tasks filtered by status.
- **Query Parameters:**
  - `status` (optional): `All`, `Pending`, `In Progress`, or `Completed`. Unrecognized values fall back safely to `All`.
- **Response:**
  - `200 OK` — Renders `templates/index.html` with matching tasks or the friendly empty-state message.

### 2. `POST /tasks`
Creates a new student task.
- **Form Parameters (`application/x-www-form-urlencoded`):**
  - `title` (required): Non-empty string (`1`–`120` chars).
  - `description` (optional): String (`<= 500` chars).
  - `priority` (optional): `Low`, `Medium`, or `High` (default `Medium`).
  - `due_date` (optional): Date string in `YYYY-MM-DD` format.
- **Validation & Responses:**
  - Valid input → Inserts task with status `Pending`, redirects `302 Found` to `/`.
  - Invalid input (blank title, invalid priority, invalid date format, or too long) → Returns `400 Bad Request` and renders `index.html` with a clear error banner.

### 3. `POST /tasks/<int:task_id>/status`
Updates the status of an existing task.
- **Path Parameter:** `task_id` (`int`).
- **Form Parameter:** `status` — Must be one of `Pending`, `In Progress`, or `Completed`.
- **Responses:**
  - Valid status & existing task → Redirects `302 Found` to `/`.
  - Invalid status → `400 Bad Request` with error message.
  - Missing `task_id` → `404 Not Found`.

### 4. `POST /tasks/<int:task_id>/delete`
Deletes an existing task by ID.
- **Path Parameter:** `task_id` (`int`).
- **Responses:**
  - Existing task → Deletes row and redirects `302 Found` to `/`.
  - Missing `task_id` → `404 Not Found`.
