import os
from flask import Flask, redirect, render_template, request, url_for

from csv_import import import_batches_from_csv
from database import get_connection, init_db
from expiry_service import (
    build_mock_whatsapp_preview,
    get_expiry_dashboard_items,
    list_temperature_logs,
    record_simulated_fridge_reading,
)
from report_service import generate_weekly_report
from transfer_service import list_transfers, transfer_batch_stock


def create_app(db_path=None):
    """Create the Flask Pharmacy Expiry & Cold-Chain Tracker app."""
    app = Flask(__name__)
    app.config["DATABASE_PATH"] = db_path or os.environ.get("DATABASE_PATH")
    app.config["SECRET_KEY"] = os.environ.get("FLASK_SECRET_KEY", "dev-local-only-key")
    init_db(app.config["DATABASE_PATH"])

    def _get_stores():
        conn = get_connection(app.config["DATABASE_PATH"])
        try:
            return [dict(r) for r in conn.execute("SELECT * FROM stores ORDER BY store_code").fetchall()]
        finally:
            conn.close()

    @app.route("/", methods=["GET", "POST"])
    def dashboard():
        temp_feedback = None
        temp_error = None
        if request.method == "POST":
            store_code = request.form.get("store_code", "")
            temp_val = request.form.get("temperature_c", "")
            try:
                reading = record_simulated_fridge_reading(
                    store_code, temp_val, db_path=app.config["DATABASE_PATH"]
                )
                temp_feedback = f"Recorded {reading['temperature_c']} C at {reading['store_code']} ({reading['status']})."
            except ValueError as exc:
                temp_error = str(exc)

        store_filter = request.args.get("store", "").strip() or None
        items = get_expiry_dashboard_items(db_path=app.config["DATABASE_PATH"], store_filter=store_filter)
        whatsapp_preview = build_mock_whatsapp_preview(items)
        temp_logs = list_temperature_logs(limit=6, db_path=app.config["DATABASE_PATH"])
        return render_template(
            "dashboard.html",
            items=items,
            stores=_get_stores(),
            store_filter=store_filter or "",
            whatsapp_preview=whatsapp_preview,
            temp_logs=temp_logs,
            temp_feedback=temp_feedback,
            temp_error=temp_error,
        )

    @app.route("/import", methods=["GET", "POST"])
    def import_page():
        result = None
        if request.method == "POST":
            csv_text = ""
            if "csv_file" in request.files and request.files["csv_file"].filename:
                csv_text = request.files["csv_file"].read().decode("utf-8", errors="replace")
            elif request.form.get("csv_text"):
                csv_text = request.form.get("csv_text", "")
            result = import_batches_from_csv(csv_text, db_path=app.config["DATABASE_PATH"])
        return render_template("import.html", result=result)

    @app.route("/transfers", methods=["GET", "POST"])
    def transfers_page():
        feedback = None
        error = None
        if request.method == "POST":
            batch_id = request.form.get("batch_id", "")
            to_store = request.form.get("to_store_code", "")
            qty = request.form.get("quantity", "")
            reason = request.form.get("reason", "")
            try:
                bid = int(batch_id)
                res = transfer_batch_stock(
                    bid, to_store, qty, reason, db_path=app.config["DATABASE_PATH"]
                )
                feedback = (
                    f"Transferred {res['transferred_qty']} units of {res['medicine_name']} "
                    f"to {res['to_store_code']}."
                )
            except ValueError as exc:
                error = str(exc)

        items = get_expiry_dashboard_items(db_path=app.config["DATABASE_PATH"])
        active_batches = [i for i in items if i["quantity"] > 0]
        return render_template(
            "transfers.html",
            batches=active_batches,
            stores=_get_stores(),
            transfers=list_transfers(db_path=app.config["DATABASE_PATH"]),
            feedback=feedback,
            error=error,
        )

    @app.route("/reports")
    def reports_page():
        summary = generate_weekly_report(db_path=app.config["DATABASE_PATH"])
        return render_template("reports.html", summary=summary)

    return app


if __name__ == "__main__":
    application = create_app()
    host = os.environ.get("FLASK_HOST", "127.0.0.1")
    port = int(os.environ.get("FLASK_PORT", "5000"))
    application.run(host=host, port=port, debug=False)
