import os
from flask import Flask, redirect, render_template, request, url_for

from career_engine import (
    LEARNING_RESOURCES,
    VALID_BUDGETS,
    VALID_INTERESTS,
    VALID_STREAMS,
    build_career_roadmap,
    validate_student_input,
)
from database import get_roadmap_by_id, init_db, list_recent_roadmaps, save_roadmap


def create_app(db_path=None):
    """Create and configure the Flask Student Career Roadmap Advisor app."""
    app = Flask(__name__)
    configured_db = db_path or os.environ.get("DATABASE_PATH")
    app.config["DATABASE_PATH"] = configured_db
    app.config["SECRET_KEY"] = os.environ.get("FLASK_SECRET_KEY", "dev-local-only-key")

    init_db(app.config["DATABASE_PATH"])

    @app.route("/")
    def index():
        recent = list_recent_roadmaps(limit=6, db_path=app.config["DATABASE_PATH"])
        return render_template("index.html", recent_roadmaps=recent)

    @app.route("/advisor", methods=["GET", "POST"])
    def advisor():
        form_values = {
            "student_name": "",
            "stream": VALID_STREAMS[0],
            "interest": VALID_INTERESTS[0],
            "budget": VALID_BUDGETS[0],
            "percentage": "",
        }
        errors = []

        if request.method == "POST":
            form_values = {
                "student_name": request.form.get("student_name", ""),
                "stream": request.form.get("stream", ""),
                "interest": request.form.get("interest", ""),
                "budget": request.form.get("budget", ""),
                "percentage": request.form.get("percentage", ""),
            }
            _, errors = validate_student_input(form_values)
            if not errors:
                roadmap = build_career_roadmap(form_values)
                roadmap_id = save_roadmap(roadmap, db_path=app.config["DATABASE_PATH"])
                return redirect(url_for("view_roadmap", roadmap_id=roadmap_id))

        return render_template(
            "student_form.html",
            streams=VALID_STREAMS,
            interests=VALID_INTERESTS,
            budgets=VALID_BUDGETS,
            form_values=form_values,
            errors=errors,
        ), (400 if errors else 200)

    @app.route("/roadmap/<int:roadmap_id>")
    def view_roadmap(roadmap_id):
        roadmap = get_roadmap_by_id(roadmap_id, db_path=app.config["DATABASE_PATH"])
        if roadmap is None:
            return render_template("roadmap.html", roadmap=None), 404
        return render_template("roadmap.html", roadmap=roadmap)

    @app.route("/resources")
    def resources():
        return render_template("resources.html", resources=LEARNING_RESOURCES)

    return app


if __name__ == "__main__":
    application = create_app()
    host = os.environ.get("FLASK_HOST", "127.0.0.1")
    port = int(os.environ.get("FLASK_PORT", "5000"))
    application.run(host=host, port=port, debug=False)
