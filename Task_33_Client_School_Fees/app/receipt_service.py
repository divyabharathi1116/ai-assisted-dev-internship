from datetime import datetime, timezone
from urllib.parse import quote
from database import get_connection


def generate_mock_upi_link(account):
    """
    Generate a clearly simulated mock UPI intent preview URI for testing/demo only.
    Does not trigger any real banking transaction.
    """
    note = quote(f"SchoolFee {account['admission_no']} {account['term_label']}")
    return (
        f"upi://pay?pa=school-demo@mockupi&pn=GreenValleySchoolDemo"
        f"&tr=SIM-{account['admission_no']}&tn={note}&am={account['amount_due_inr']:.2f}&cu=INR"
    )


def record_simulated_payment(account_id, payment_mode="SIMULATED_UPI", db_path=None):
    """Mark a fee account as PAID and issue an instant numbered simulated receipt."""
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    conn = get_connection(db_path)
    try:
        acc = conn.execute("SELECT * FROM fee_accounts WHERE id = ?", (account_id,)).fetchone()
        if acc is None:
            raise ValueError("Fee account not found.")
        if acc["status"] == "PAID":
            existing = conn.execute("SELECT * FROM receipts WHERE account_id = ?", (account_id,)).fetchone()
            return dict(existing) if existing else None

        receipt_no = f"RCPT-{acc['admission_no']}-{datetime.now(timezone.utc).strftime('%Y%m%d%H%M%S')}"
        sim_ref = f"SIMUPI-{acc['id']}-{datetime.now(timezone.utc).strftime('%H%M%S')}"

        conn.execute(
            "UPDATE fee_accounts SET status = 'PAID', updated_at = ? WHERE id = ?",
            (now, account_id),
        )
        cur = conn.execute(
            """
            INSERT INTO receipts (receipt_no, account_id, amount_paid_inr, payment_mode, simulated_upi_ref, issued_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (receipt_no, account_id, acc["amount_due_inr"], payment_mode, sim_ref, now),
        )
        conn.commit()
        row = conn.execute("SELECT * FROM receipts WHERE id = ?", (cur.lastrowid,)).fetchone()
        return dict(row)
    finally:
        conn.close()


def get_receipt_by_account(account_id, db_path=None):
    """Return simulated receipt joined with minimal student display details."""
    conn = get_connection(db_path)
    try:
        row = conn.execute(
            """
            SELECT r.*, f.admission_no, f.student_name, f.class_section, f.term_label
            FROM receipts r
            JOIN fee_accounts f ON f.id = r.account_id
            WHERE r.account_id = ?
            ORDER BY r.id DESC
            LIMIT 1
            """,
            (account_id,),
        ).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()
