import os
from flask import Flask, Response, redirect, render_template, request, url_for

from database import get_connection, init_db
from drive_service import create_drive, get_drive, list_drives, record_drive_attendance
from shortlist_service import export_shortlist_csv, generate_drive_shortlist
from student_service import (
    VALID_DEPARTMENTS,
    create_or_import_student,
    import_students_csv,
    list_students,
    update_student_self_profile,
)
from verification_service import staff_verify_student


def create_app(db_path=None):
    """Create and configure the Flask College Placement & Shortlisting app."""
    app = Flask(__name__)
    app.config["DATABASE_PATH"] = db_path or os.environ.get("DATABASE_PATH")
    app.config["SECRET_KEY"] = os.environ.get("FLASK_SECRET_KEY", "dev-local-only-key")
    init_db(app.config["DATABASE_PATH"])

    @app.route("/", methods=["GET", "POST"])
    def dashboard():
        feedback = None
        error = None
        if request.method == "POST":
            action = request.form.get("action", "")
            try:
                if action == "add_student":
                    create_or_import_student(request.form, db_path=app.config["DATABASE_PATH"])
                    feedback = "Student added with PENDING verification status."
                elif action == "import_csv":
                    res = import_students_csv(request.form.get("csv_text", ""), db_path=app.config["DATABASE_PATH"])
                    feedback = f"Imported {res['inserted']} students."
                    if res["errors"]:
                        error = " | ".join(res["errors"])
            except ValueError as exc:
                error = str(exc)

        dept = request.args.get("dept", "ALL")
        students = list_students(dept_filter=dept, db_path=app.config["DATABASE_PATH"])
        drives = list_drives(db_path=app.config["DATABASE_PATH"])
        return render_template(
            "dashboard.html",
            students=students,
            drives=drives,
            departments=VALID_DEPARTMENTS,
            dept_filter=dept,
            feedback=feedback,
            error=error,
        )

    @app.route("/student/<int:student_id>", methods=["GET", "POST"])
    def student_profile(student_id):
        feedback = None
        error = None
        if request.method == "POST":
            mode = request.form.get("mode", "")
            try:
                if mode == "student_self_edit":
                    # Students can update skills/resume ONLY; cannot pass verification fields.
                    if "verification_status" in request.form:
                        raise PermissionError("Students cannot self-verify academic records.")
                    update_student_self_profile(
                        student_id,
                        request.form.get("skills", ""),
                        request.form.get("resume_link", ""),
                        db_path=app.config["DATABASE_PATH"],
                    )
                    feedback = "Student skills and resume updated (academic verification unchanged)."
                elif mode == "staff_verify":
                    staff_verify_student(
                        student_id=student_id,
                        staff_name=request.form.get("staff_name", ""),
                        role=request.form.get("actor_role", "STUDENT"),
                        cgpa=request.form.get("cgpa"),
                        active_backlogs=request.form.get("active_backlogs"),
                        status=request.form.get("verification_status", "VERIFIED"),
                        db_path=app.config["DATABASE_PATH"],
                    )
                    feedback = "Staff verification recorded."
            except (ValueError, PermissionError) as exc:
                error = str(exc)

        conn = get_connection(app.config["DATABASE_PATH"])
        try:
            row = conn.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone()
        finally:
            conn.close()
        if row is None:
            return render_template("student_profile.html", student=None), 404
        return render_template(
            "student_profile.html",
            student=dict(row),
            feedback=feedback,
            error=error,
        ), (403 if error and "Only Placement Staff" in error or error and "self-verify" in error else 200)

    @app.route("/drives", methods=["GET", "POST"])
    def drives_page():
        error = None
        if request.method == "POST":
            try:
                drive_id = create_drive(request.form, db_path=app.config["DATABASE_PATH"])
                return redirect(url_for("drive_detail", drive_id=drive_id))
            except ValueError as exc:
                error = str(exc)
        return render_template(
            "drives.html",
            drives=list_drives(db_path=app.config["DATABASE_PATH"]),
            error=error,
        )

    @app.route("/drives/<int:drive_id>", methods=["GET", "POST"])
    def drive_detail(drive_id):
        drive = get_drive(drive_id, db_path=app.config["DATABASE_PATH"])
        if drive is None:
            return render_template("drive_detail.html", drive=None), 404

        if request.method == "POST":
            student_id = int(request.form.get("student_id", "0"))
            att_status = request.form.get("attendance_status", "REGISTERED")
            record_drive_attendance(drive_id, student_id, att_status, db_path=app.config["DATABASE_PATH"])

        shortlist = generate_drive_shortlist(drive, db_path=app.config["DATABASE_PATH"])
        return render_template("drive_detail.html", drive=drive, shortlist=shortlist)

    @app.route("/drives/<int:drive_id>/export.csv")
    def export_drive_csv(drive_id):
        drive = get_drive(drive_id, db_path=app.config["DATABASE_PATH"])
        if drive is None:
            return "Drive not found", 404
        csv_data = export_shortlist_csv(drive, db_path=app.config["DATABASE_PATH"])
        return Response(
            csv_data,
            mimetype="text/csv",
            headers={"Content-Disposition": f"attachment; filename=shortlist_drive_{drive_id}.csv"},
        )

    return app


if __name__ == "__main__":
    application = create_app()
    host = os.environ.get("FLASK_HOST", "127.0.0.1")
    port = int(os.environ.get("FLASK_PORT", "5000"))
    application.run(host=host, port=port, debug=False)
