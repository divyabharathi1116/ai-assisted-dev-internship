import os
from flask import Flask, redirect, render_template, request, url_for

from claim_service import (
    VALID_DEFECT_ZONES,
    VALID_STATUSES,
    create_casting_batch,
    create_warranty_claim,
    list_batches,
    list_claims,
    update_claim_inspection,
)
from database import init_db
from report_service import generate_weekly_failure_report


def create_app(db_path=None, upload_dir=None):
    """Create and configure the Flask Casting Failure & Warranty Tracker app."""
    app = Flask(__name__)
    app.config["DATABASE_PATH"] = db_path or os.environ.get("DATABASE_PATH")
    app.config["UPLOAD_DIR"] = upload_dir or os.path.join(os.path.dirname(os.path.abspath(__file__)), "uploads")
    app.config["SECRET_KEY"] = os.environ.get("FLASK_SECRET_KEY", "dev-local-only-key")
    init_db(app.config["DATABASE_PATH"])

    @app.route("/", methods=["GET", "POST"])
    def dashboard():
        feedback = None
        error = None
        if request.method == "POST":
            action = request.form.get("action", "")
            try:
                if action == "add_batch":
                    create_casting_batch(request.form, db_path=app.config["DATABASE_PATH"])
                    feedback = "Casting heat/batch registered."
                elif action == "add_claim":
                    img_file = request.files.get("claim_image")
                    img_name = img_file.filename if img_file and img_file.filename else ""
                    img_bytes = img_file.read() if img_name else b""
                    create_warranty_claim(
                        request.form,
                        image_filename=img_name,
                        image_bytes=img_bytes,
                        upload_dir=app.config["UPLOAD_DIR"],
                        db_path=app.config["DATABASE_PATH"],
                    )
                    feedback = "Warranty claim logged."
                elif action == "update_claim":
                    update_claim_inspection(
                        int(request.form.get("claim_id", "0")),
                        request.form.get("inspection_status", "OPEN"),
                        request.form.get("suspected_factor", ""),
                        db_path=app.config["DATABASE_PATH"],
                    )
                    feedback = "Inspection status updated."
            except ValueError as exc:
                error = str(exc)

        zone = request.args.get("zone", "ALL")
        status = request.args.get("status", "ALL")
        claims = list_claims(defect_zone=zone, status=status, db_path=app.config["DATABASE_PATH"])
        batches = list_batches(db_path=app.config["DATABASE_PATH"])
        return render_template(
            "dashboard.html",
            claims=claims,
            batches=batches,
            zones=VALID_DEFECT_ZONES,
            statuses=VALID_STATUSES,
            zone_filter=zone,
            status_filter=status,
            feedback=feedback,
            error=error,
        ), (400 if error else 200)

    @app.route("/reports")
    def reports_page():
        summary = generate_weekly_failure_report(db_path=app.config["DATABASE_PATH"])
        return render_template("reports.html", summary=summary)

    return app


if __name__ == "__main__":
    application = create_app()
    host = os.environ.get("FLASK_HOST", "127.0.0.1")
    port = int(os.environ.get("FLASK_PORT", "5000"))
    application.run(host=host, port=port, debug=False)
