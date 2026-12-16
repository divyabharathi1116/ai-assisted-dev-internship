import os
from flask import Flask, Response, redirect, render_template, request, url_for

from database import get_connection, init_db
from fee_service import (
    export_fee_ledger_csv,
    get_fee_summary,
    import_fee_accounts_csv,
    list_fee_accounts,
)
from notification_service import generate_parent_notices, log_parent_notice
from receipt_service import (
    generate_mock_upi_link,
    get_receipt_by_account,
    record_simulated_payment,
)


def create_app(db_path=None):
    """Create and configure the Flask School Fee Collection & Parent Notice app."""
    app = Flask(__name__)
    app.config["DATABASE_PATH"] = db_path or os.environ.get("DATABASE_PATH")
    app.config["SECRET_KEY"] = os.environ.get("FLASK_SECRET_KEY", "dev-local-only-key")
    init_db(app.config["DATABASE_PATH"])

    @app.route("/")
    def dashboard():
        status_filter = request.args.get("status", "ALL").strip().upper()
        search_query = request.args.get("q", "").strip()
        accounts = list_fee_accounts(
            status_filter=status_filter,
            search_query=search_query,
            db_path=app.config["DATABASE_PATH"],
        )
        summary = get_fee_summary(db_path=app.config["DATABASE_PATH"])
        return render_template(
            "dashboard.html",
            accounts=accounts,
            summary=summary,
            status_filter=status_filter,
            search_query=search_query,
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
            result = import_fee_accounts_csv(csv_text, db_path=app.config["DATABASE_PATH"])
        return render_template("import.html", result=result)

    @app.route("/account/<int:account_id>")
    def account_detail(account_id):
        conn = get_connection(app.config["DATABASE_PATH"])
        try:
            row = conn.execute("SELECT * FROM fee_accounts WHERE id = ?", (account_id,)).fetchone()
        finally:
            conn.close()
        if row is None:
            return render_template("account_detail.html", account=None), 404

        account = dict(row)
        upi_link = generate_mock_upi_link(account)
        notices = generate_parent_notices(account)
        receipt = get_receipt_by_account(account_id, db_path=app.config["DATABASE_PATH"])
        return render_template(
            "account_detail.html",
            account=account,
            upi_link=upi_link,
            notices=notices,
            receipt=receipt,
        )

    @app.route("/account/<int:account_id>/pay", methods=["POST"])
    def pay_simulated(account_id):
        mode = request.form.get("payment_mode", "SIMULATED_UPI")
        record_simulated_payment(account_id, payment_mode=mode, db_path=app.config["DATABASE_PATH"])
        return redirect(url_for("account_detail", account_id=account_id))

    @app.route("/account/<int:account_id>/notice", methods=["POST"])
    def save_notice(account_id):
        conn = get_connection(app.config["DATABASE_PATH"])
        try:
            row = conn.execute("SELECT * FROM fee_accounts WHERE id = ?", (account_id,)).fetchone()
        finally:
            conn.close()
        if row is not None:
            notices = generate_parent_notices(dict(row))
            log_parent_notice(account_id, "BASIC_SMS_PREVIEW", notices["sms_text"], db_path=app.config["DATABASE_PATH"])
        return redirect(url_for("account_detail", account_id=account_id))

    @app.route("/export.csv")
    def export_csv():
        csv_data = export_fee_ledger_csv(db_path=app.config["DATABASE_PATH"])
        return Response(
            csv_data,
            mimetype="text/csv",
            headers={"Content-Disposition": "attachment; filename=school_fee_ledger.csv"},
        )

    return app


if __name__ == "__main__":
    application = create_app()
    host = os.environ.get("FLASK_HOST", "127.0.0.1")
    port = int(os.environ.get("FLASK_PORT", "5000"))
    application.run(host=host, port=port, debug=False)
