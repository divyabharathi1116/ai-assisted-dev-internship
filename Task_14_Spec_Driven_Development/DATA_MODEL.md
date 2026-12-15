# Data Model – Student Task Planner

Database Engine: **SQLite** (`tasks.db`)  
Table Name: **`tasks`**

## Schema Definition

```sql
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    priority TEXT NOT NULL DEFAULT 'Medium',
    due_date TEXT NOT NULL DEFAULT '',
    status TEXT NOT NULL DEFAULT 'Pending',
    created_at TEXT NOT NULL
);
```

## Field Descriptions

| Column | Type | Required | Description |
|---|---|---|---|
| `id` | `INTEGER` | Yes (PK) | Unique auto-incrementing Task ID. |
| `title` | `TEXT` | Yes | Short task title (1–120 characters, non-empty). |
| `description` | `TEXT` | No | Optional study notes or details (defaults to `""`). |
| `priority` | `TEXT` | Yes | Task urgency: `Low`, `Medium`, or `High` (defaults to `Medium`). |
| `due_date` | `TEXT` | No | Optional due date formatted as `YYYY-MM-DD` (or `""`). |
| `status` | `TEXT` | Yes | Workflow state: `Pending`, `In Progress`, or `Completed` (defaults to `Pending`). |
| `created_at` | `TEXT` | Yes | UTC/local timestamp (`YYYY-MM-DD HH:MM:SS`) recorded when the task was created. |
