"""SQLite persistence layer for the Student Task Planner."""

from contextlib import closing
from datetime import datetime
from pathlib import Path
import sqlite3

DEFAULT_DB_PATH = Path(__file__).with_name("tasks.db")


def _connect(db_path=DEFAULT_DB_PATH):
    """Open a SQLite connection with dictionary-style row access."""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path=DEFAULT_DB_PATH):
    """Create the tasks table automatically if it does not exist."""
    with closing(_connect(db_path)) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL DEFAULT '',
                priority TEXT NOT NULL DEFAULT 'Medium',
                due_date TEXT NOT NULL DEFAULT '',
                status TEXT NOT NULL DEFAULT 'Pending',
                created_at TEXT NOT NULL
            )
            """
        )
        conn.commit()


def add_task(title, description="", priority="Medium", due_date="", db_path=DEFAULT_DB_PATH):
    """Insert a new task into SQLite and return its generated ID."""
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with closing(_connect(db_path)) as conn:
        cursor = conn.execute(
            """
            INSERT INTO tasks (title, description, priority, due_date, status, created_at)
            VALUES (?, ?, ?, ?, 'Pending', ?)
            """,
            (title, description, priority, due_date, created_at),
        )
        conn.commit()
        return cursor.lastrowid


def get_tasks(status_filter="All", db_path=DEFAULT_DB_PATH):
    """Return tasks ordered newest first, optionally filtered by status."""
    with closing(_connect(db_path)) as conn:
        if status_filter and status_filter != "All":
            rows = conn.execute(
                "SELECT * FROM tasks WHERE status = ? ORDER BY id DESC",
                (status_filter,),
            ).fetchall()
        else:
            rows = conn.execute("SELECT * FROM tasks ORDER BY id DESC").fetchall()
        return [dict(row) for row in rows]


def update_task_status(task_id, new_status, db_path=DEFAULT_DB_PATH):
    """Update a task's status; return True if a row was updated."""
    with closing(_connect(db_path)) as conn:
        cursor = conn.execute(
            "UPDATE tasks SET status = ? WHERE id = ?",
            (new_status, task_id),
        )
        conn.commit()
        return cursor.rowcount > 0


def delete_task(task_id, db_path=DEFAULT_DB_PATH):
    """Delete a task by ID; return True if a row was deleted."""
    with closing(_connect(db_path)) as conn:
        cursor = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()
        return cursor.rowcount > 0
