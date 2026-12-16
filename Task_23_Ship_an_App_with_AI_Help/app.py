"""Flask application for the Student Study Planner."""

from functools import wraps
import hmac
import os
from pathlib import Path
import secrets

from flask import Flask, abort, flash, redirect, render_template, request, session, url_for

from auth import authenticate_user, register_account
from database import DEFAULT_DB_PATH, DatabaseError, get_user_by_id, init_db
from tasks import (
    VALID_PRIORITIES,
    create_study_task,
    delete_user_task,
    list_user_tasks,
    toggle_user_task,
    update_user_task,
)

PLACEHOLDER_KEY = "replace-with-a-random-64-char-hex-secret"


def load_local_env():
    """Load key=value pairs from .env into os.environ if .env exists locally."""
    env_path = Path(__file__).with_name(".env")
    if not env_path.exists():
        return
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip())


def create_app(test_config=None):
    """Create and configure the Student Study Planner Flask application."""
    load_local_env()

    flask_app = Flask(__name__)
    if test_config:
        flask_app.config.update(test_config)

    secret_key = flask_app.config.get("SECRET_KEY") or os.environ.get("FLASK_SECRET_KEY", "")
    if not secret_key or secret_key == PLACEHOLDER_KEY:
        raise RuntimeError(
            "FLASK_SECRET_KEY environment variable must be set to a secure random value."
        )

    db_path = flask_app.config.get("DB_PATH") or Path(
        os.environ.get("STUDY_PLANNER_DB", str(DEFAULT_DB_PATH))
    )

    flask_app.config.update(
        SECRET_KEY=secret_key,
        DB_PATH=db_path,
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
    )

    init_db(db_path)

    def get_csrf_token():
        if "csrf_token" not in session:
            session["csrf_token"] = secrets.token_urlsafe(32)
        return session["csrf_token"]

    @flask_app.context_processor
    def inject_template_globals():
        current_user = None
        if "user_id" in session:
            try:
                current_user = get_user_by_id(session["user_id"], db_path=flask_app.config["DB_PATH"])
            except DatabaseError:
                current_user = None
        return {
            "csrf_token": get_csrf_token,
            "current_user": current_user,
            "priorities": VALID_PRIORITIES,
        }

    @flask_app.before_request
    def verify_csrf_on_post():
        if request.method == "POST":
            expected = session.get("csrf_token", "")
            provided = request.form.get("csrf_token", "")
            if not expected or not provided or not hmac.compare_digest(expected, provided):
                abort(403, description="Invalid or missing CSRF token.")

    def login_required(view_fn):
        @wraps(view_fn)
        def wrapped(*args, **kwargs):
            if "user_id" not in session:
                flash("Please log in to view your study planner.", "error")
                return redirect(url_for("login"))
            return view_fn(*args, **kwargs)

        return wrapped

    @flask_app.route("/", methods=["GET"])
    def home():
        if "user_id" in session:
            return redirect(url_for("dashboard"))
        return redirect(url_for("login"))

    @flask_app.route("/register", methods=["GET", "POST"])
    def register():
        if request.method == "POST":
            full_name = request.form.get("full_name", "")
            email = request.form.get("email", "")
            password = request.form.get("password", "")
            ok, result = register_account(
                full_name, email, password, db_path=flask_app.config["DB_PATH"]
            )
            if ok:
                flash("Account created successfully. Please log in.", "success")
                return redirect(url_for("login"))
            return render_template("register.html", error_message=result), 400
        return render_template("register.html", error_message=None)

    @flask_app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "POST":
            email = request.form.get("email", "")
            password = request.form.get("password", "")
            ok, result = authenticate_user(
                email, password, db_path=flask_app.config["DB_PATH"]
            )
            if ok:
                csrf = session.get("csrf_token") or secrets.token_urlsafe(32)
                session.clear()
                session["csrf_token"] = csrf
                session["user_id"] = result["id"]
                return redirect(url_for("dashboard"))
            return render_template("login.html", error_message=result), 401
        return render_template("login.html", error_message=None)

    @flask_app.route("/logout", methods=["POST"])
    def logout():
        session.clear()
        flash("You have been logged out securely.", "success")
        return redirect(url_for("login"))

    @flask_app.route("/dashboard", methods=["GET"])
    @login_required
    def dashboard():
        user_tasks = list_user_tasks(session["user_id"], db_path=flask_app.config["DB_PATH"])
        return render_template("dashboard.html", tasks=user_tasks, error_message=None)

    @flask_app.route("/tasks", methods=["POST"])
    @login_required
    def add_task():
        title = request.form.get("title", "")
        subject = request.form.get("subject", "")
        priority = request.form.get("priority", "Medium")
        due_date = request.form.get("due_date", "")

        try:
            create_study_task(
                session["user_id"],
                title,
                subject,
                priority,
                due_date,
                db_path=flask_app.config["DB_PATH"],
            )
            flash("Study task added.", "success")
            return redirect(url_for("dashboard"))
        except (ValueError, DatabaseError) as err:
            user_tasks = list_user_tasks(session["user_id"], db_path=flask_app.config["DB_PATH"])
            return render_template("dashboard.html", tasks=user_tasks, error_message=str(err)), 400

    @flask_app.route("/tasks/<int:task_id>/update", methods=["POST"])
    @login_required
    def edit_task(task_id):
        title = request.form.get("title", "")
        subject = request.form.get("subject", "")
        priority = request.form.get("priority", "Medium")
        due_date = request.form.get("due_date", "")
        completed = request.form.get("completed") == "on"

        try:
            updated = update_user_task(
                session["user_id"],
                task_id,
                title,
                subject,
                priority,
                due_date,
                completed,
                db_path=flask_app.config["DB_PATH"],
            )
        except (ValueError, DatabaseError) as err:
            user_tasks = list_user_tasks(session["user_id"], db_path=flask_app.config["DB_PATH"])
            return render_template("dashboard.html", tasks=user_tasks, error_message=str(err)), 400

        if not updated:
            abort(404, description="Study task not found.")

        flash("Study task updated.", "success")
        return redirect(url_for("dashboard"))

    @flask_app.route("/tasks/<int:task_id>/toggle", methods=["POST"])
    @login_required
    def toggle_task(task_id):
        toggled = toggle_user_task(
            session["user_id"], task_id, db_path=flask_app.config["DB_PATH"]
        )
        if not toggled:
            abort(404, description="Study task not found.")
        return redirect(url_for("dashboard"))

    @flask_app.route("/tasks/<int:task_id>/delete", methods=["POST"])
    @login_required
    def remove_task(task_id):
        deleted = delete_user_task(
            session["user_id"], task_id, db_path=flask_app.config["DB_PATH"]
        )
        if not deleted:
            abort(404, description="Study task not found.")
        flash("Study task deleted.", "success")
        return redirect(url_for("dashboard"))

    return flask_app


if __name__ == "__main__":
    create_app().run(debug=False)
