# Test Cases – Student Task Planner

All 7 automated Flask `test_client()` cases are implemented in `TestStudentTaskPlanner` inside `app.py` and executed via:

```powershell
py app.py --test
```

**Observed Run Result (Python 3.15.2, Flask 3.1.3):** `Ran 7 tests in 0.743s — OK`

| # | Test Method | What It Tests | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| 1 | `test_empty_state_message` | `GET /` with empty DB | `200 OK` and `"No tasks found"` message | `200 OK`, message rendered | Passed |
| 2 | `test_add_valid_task_and_display` | `POST /tasks` with valid title, description, priority, due date | Redirects and displays task details | `200 OK` after redirect, all fields displayed | Passed |
| 3 | `test_reject_empty_task_title` | `POST /tasks` with `"   "` title | `400 Bad Request` and `"Task title cannot be empty."` | `400`, error banner rendered | Passed |
| 4 | `test_reject_invalid_priority_and_date` | `POST /tasks` with `"Urgent"` priority and `"20-12-2026"` date | `400 Bad Request` with validation errors | `400`, both validation errors rendered | Passed |
| 5 | `test_update_status_and_filter` | Update task to `Completed`, filter `/?status=Pending` and `/?status=Completed` | Filtered pages show only matching tasks | Both filtered views matched accurately | Passed |
| 6 | `test_delete_task` | `POST /tasks/<id>/delete` | Removes task and returns to empty state | Task removed, `"No tasks found"` shown | Passed |
| 7 | `test_update_or_delete_missing_task_returns_404` | Update/delete task ID `999` | Both return `404 Not Found` | Both returned `404` | Passed |
