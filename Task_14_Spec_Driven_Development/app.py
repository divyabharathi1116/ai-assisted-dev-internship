"""Flask application for the Student Task Planner."""

from datetime import datetime
import sys
import tempfile
import unittest
from pathlib import Path

from flask import Flask, redirect, render_template, request, url_for

from database import (
    DEFAULT_DB_PATH,
    add_task,
    delete_task,
    get_tasks,
    init_db,
    update_task_status,
)

VALID_PRIORITIES = ("Low", "Medium", "High")
VALID_STATUSES = ("Pending", "In Progress", "Completed")


def validate_task_input(title, description, priority, due_date):
    """Validate incoming task form fields according to SPECIFICATION.md."""
    clean_title = (title or "").strip()
    if not clean_title:
        raise ValueError("Task title cannot be empty.")
    if len(clean_title) > 120:
        raise ValueError("Task title must be 120 characters or fewer.")

    clean_description = (description or "").strip()
    if len(clean_description) > 500:
        raise ValueError("Description must be 500 characters or fewer.")

    clean_priority = (priority or "Medium").strip()
    if clean_priority not in VALID_PRIORITIES:
        raise ValueError("Priority must be Low, Medium, or High.")

    clean_due_date = (due_date or "").strip()
    if clean_due_date:
        try:
            datetime.strptime(clean_due_date, "%Y-%m-%d")
        except ValueError as exc:
            raise ValueError("Due date must follow YYYY-MM-DD format.") from exc

    return clean_title, clean_description, clean_priority, clean_due_date


def create_app(db_path=DEFAULT_DB_PATH):
    """Create and configure the Flask Student Task Planner application."""
    flask_app = Flask(__name__)
    flask_app.config["DB_PATH"] = db_path
    init_db(db_path)

    @flask_app.route("/", methods=["GET"])
    def index():
        status_filter = request.args.get("status", "All").strip()
        if status_filter != "All" and status_filter not in VALID_STATUSES:
            status_filter = "All"

        tasks = get_tasks(status_filter=status_filter, db_path=flask_app.config["DB_PATH"])
        return render_template(
            "index.html",
            tasks=tasks,
            active_status=status_filter,
            priorities=VALID_PRIORITIES,
            statuses=VALID_STATUSES,
            error_message=None,
        )

    @flask_app.route("/tasks", methods=["POST"])
    def create_task():
        title = request.form.get("title", "")
        description = request.form.get("description", "")
        priority = request.form.get("priority", "Medium")
        due_date = request.form.get("due_date", "")

        try:
            clean_title, clean_desc, clean_priority, clean_due = validate_task_input(
                title, description, priority, due_date
            )
        except ValueError as err:
            tasks = get_tasks(status_filter="All", db_path=flask_app.config["DB_PATH"])
            return (
                render_template(
                    "index.html",
                    tasks=tasks,
                    active_status="All",
                    priorities=VALID_PRIORITIES,
                    statuses=VALID_STATUSES,
                    error_message=str(err),
                ),
                400,
            )

        add_task(
            clean_title,
            description=clean_desc,
            priority=clean_priority,
            due_date=clean_due,
            db_path=flask_app.config["DB_PATH"],
        )
        return redirect(url_for("index"))

    @flask_app.route("/tasks/<int:task_id>/status", methods=["POST"])
    def change_status(task_id):
        new_status = request.form.get("status", "").strip()
        if new_status not in VALID_STATUSES:
            tasks = get_tasks(status_filter="All", db_path=flask_app.config["DB_PATH"])
            return (
                render_template(
                    "index.html",
                    tasks=tasks,
                    active_status="All",
                    priorities=VALID_PRIORITIES,
                    statuses=VALID_STATUSES,
                    error_message="Invalid status selected.",
                ),
                400,
            )

        updated = update_task_status(task_id, new_status, db_path=flask_app.config["DB_PATH"])
        if not updated:
            return "Task not found.", 404
        return redirect(url_for("index"))

    @flask_app.route("/tasks/<int:task_id>/delete", methods=["POST"])
    def remove_task(task_id):
        deleted = delete_task(task_id, db_path=flask_app.config["DB_PATH"])
        if not deleted:
            return "Task not found.", 404
        return redirect(url_for("index"))

    return flask_app


app = create_app()


class TestStudentTaskPlanner(unittest.TestCase):
    """Automated tests verifying Flask routes, SQLite storage, and validation."""

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_dir.name) / "test_tasks.db"
        self.test_app = create_app(db_path=self.db_path)
        self.client = self.test_app.test_client()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_empty_state_message(self):
        res = self.client.get("/")
        self.assertEqual(res.status_code, 200)
        self.assertIn(b"No tasks found", res.data)

    def test_add_valid_task_and_display(self):
        res = self.client.post(
            "/tasks",
            data={
                "title": "Finish SQL Homework",
                "description": "Practice JOIN and GROUP BY queries",
                "priority": "High",
                "due_date": "2026-12-20",
            },
            follow_redirects=True,
        )
        self.assertEqual(res.status_code, 200)
        self.assertIn(b"Finish SQL Homework", res.data)
        self.assertIn(b"High", res.data)
        self.assertIn(b"2026-12-20", res.data)

    def test_reject_empty_task_title(self):
        res = self.client.post(
            "/tasks",
            data={"title": "   ", "priority": "Medium"},
        )
        self.assertEqual(res.status_code, 400)
        self.assertIn(b"Task title cannot be empty.", res.data)

    def test_reject_invalid_priority_and_date(self):
        res_p = self.client.post(
            "/tasks",
            data={"title": "Read Notes", "priority": "Urgent"},
        )
        self.assertEqual(res_p.status_code, 400)
        self.assertIn(b"Priority must be Low, Medium, or High.", res_p.data)

        res_d = self.client.post(
            "/tasks",
            data={"title": "Read Notes", "priority": "Low", "due_date": "20-12-2026"},
        )
        self.assertEqual(res_d.status_code, 400)
        self.assertIn(b"YYYY-MM-DD", res_d.data)

    def test_update_status_and_filter(self):
        task_id = add_task("Write Unit Tests", priority="Medium", db_path=self.db_path)
        add_task("Review Notes", priority="Low", db_path=self.db_path)

        res_upd = self.client.post(
            f"/tasks/{task_id}/status",
            data={"status": "Completed"},
            follow_redirects=True,
        )
        self.assertEqual(res_upd.status_code, 200)

        res_pending = self.client.get("/?status=Pending")
        self.assertIn(b"Review Notes", res_pending.data)
        self.assertNotIn(b"Write Unit Tests", res_pending.data)

        res_completed = self.client.get("/?status=Completed")
        self.assertIn(b"Write Unit Tests", res_completed.data)
        self.assertNotIn(b"Review Notes", res_completed.data)

    def test_delete_task(self):
        task_id = add_task("Temporary Task", db_path=self.db_path)
        res = self.client.post(f"/tasks/{task_id}/delete", follow_redirects=True)
        self.assertEqual(res.status_code, 200)
        self.assertNotIn(b"Temporary Task", res.data)
        self.assertIn(b"No tasks found", res.data)

    def test_update_or_delete_missing_task_returns_404(self):
        self.assertEqual(
            self.client.post("/tasks/999/status", data={"status": "Completed"}).status_code,
            404,
        )
        self.assertEqual(self.client.post("/tasks/999/delete").status_code, 404)


if __name__ == "__main__":
    if "--test" in sys.argv:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestStudentTaskPlanner)
        result = unittest.TextTestRunner(verbosity=2).run(suite)
        sys.exit(0 if result.wasSuccessful() else 1)
    app.run(debug=False)
