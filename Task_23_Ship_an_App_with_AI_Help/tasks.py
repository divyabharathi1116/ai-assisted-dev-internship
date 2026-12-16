"""Study task CRUD operations scoped strictly to the logged-in user."""

from contextlib import closing
from datetime import datetime
import sqlite3

from database import DatabaseError, get_connection

VALID_PRIORITIES = ("Low", "Medium", "High")


def validate_task_fields(title, subject, priority, due_date):
    """Validate study task form inputs."""
    clean_title = (title or "").strip()
    if not clean_title or len(clean_title) > 120:
        raise ValueError("Task title must be between 1 and 120 characters.")

    clean_subject = (subject or "").strip()
    if not clean_subject or len(clean_subject) > 60:
        raise ValueError("Subject must be between 1 and 60 characters.")

    clean_priority = (priority or "Medium").strip()
    if clean_priority not in VALID_PRIORITIES:
        raise ValueError("Priority must be Low, Medium, or High.")

    clean_due_date = (due_date or "").strip()
    if clean_due_date:
        try:
            datetime.strptime(clean_due_date, "%Y-%m-%d")
        except ValueError as exc:
            raise ValueError("Due date must use YYYY-MM-DD format.") from exc

    return clean_title, clean_subject, clean_priority, clean_due_date


def create_study_task(user_id, title, subject, priority, due_date, db_path):
    """Create a study task owned by user_id."""
    clean_title, clean_subject, clean_priority, clean_due = validate_task_fields(
        title, subject, priority, due_date
    )
    try:
        with closing(get_connection(db_path)) as conn:
            cursor = conn.execute(
                """
                INSERT INTO study_tasks (user_id, title, subject, priority, due_date, completed)
                VALUES (?, ?, ?, ?, ?, 0)
                """,
                (user_id, clean_title, clean_subject, clean_priority, clean_due),
            )
            conn.commit()
            return cursor.lastrowid
    except sqlite3.Error as exc:
        raise DatabaseError("Unable to save study task.") from exc


def list_user_tasks(user_id, db_path):
    """Return all study tasks belonging to user_id."""
    try:
        with closing(get_connection(db_path)) as conn:
            rows = conn.execute(
                """
                SELECT id, user_id, title, subject, priority, due_date, completed, created_at
                FROM study_tasks
                WHERE user_id = ?
                ORDER BY completed ASC, id DESC
                """,
                (user_id,),
            ).fetchall()
            return [dict(row) for row in rows]
    except sqlite3.Error as exc:
        raise DatabaseError("Unable to load study tasks.") from exc


def update_user_task(user_id, task_id, title, subject, priority, due_date, completed, db_path):
    """Update a study task only if owned by user_id."""
    clean_title, clean_subject, clean_priority, clean_due = validate_task_fields(
        title, subject, priority, due_date
    )
    completed_flag = 1 if completed else 0
    try:
        with closing(get_connection(db_path)) as conn:
            cursor = conn.execute(
                """
                UPDATE study_tasks
                SET title = ?, subject = ?, priority = ?, due_date = ?, completed = ?
                WHERE id = ? AND user_id = ?
                """,
                (clean_title, clean_subject, clean_priority, clean_due, completed_flag, task_id, user_id),
            )
            conn.commit()
            return cursor.rowcount > 0
    except sqlite3.Error as exc:
        raise DatabaseError("Unable to update study task.") from exc


def toggle_user_task(user_id, task_id, db_path):
    """Toggle completed status for a task owned by user_id."""
    try:
        with closing(get_connection(db_path)) as conn:
            cursor = conn.execute(
                """
                UPDATE study_tasks
                SET completed = CASE WHEN completed = 1 THEN 0 ELSE 1 END
                WHERE id = ? AND user_id = ?
                """,
                (task_id, user_id),
            )
            conn.commit()
            return cursor.rowcount > 0
    except sqlite3.Error as exc:
        raise DatabaseError("Unable to toggle task status.") from exc


def delete_user_task(user_id, task_id, db_path):
    """Delete a study task only if owned by user_id."""
    try:
        with closing(get_connection(db_path)) as conn:
            cursor = conn.execute(
                "DELETE FROM study_tasks WHERE id = ? AND user_id = ?",
                (task_id, user_id),
            )
            conn.commit()
            return cursor.rowcount > 0
    except sqlite3.Error as exc:
        raise DatabaseError("Unable to delete study task.") from exc
