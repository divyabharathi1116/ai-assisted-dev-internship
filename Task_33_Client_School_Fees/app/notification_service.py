from datetime import datetime, timezone
from database import get_connection


def generate_parent_notices(account):
    """
    Build two plain-language parent fee reminders:
    1) Smartphone notice (with mock UPI preview note)
    2) Basic-phone SMS & printable slip text (no internet/smartphone required)
    """
    sms_text = (
        f"Dear Parent of {account['student_name']} ({account['class_section']}, Adm {account['admission_no']}): "
        f"{account['term_label']} fee Rs.{account['amount_due_inr']:.2f} is due by {account['due_date']}. "
        f"Pay at school office cash/card counter OR via school mock UPI slip (Demo Preview). Thank you."
    )
    printable_slip = (
        f"SCHOOL FEE REMINDER SLIP (PRINT / OFFICE COPY)\n"
        f"Student: {account['student_name']} | Class: {account['class_section']} | Adm No: {account['admission_no']}\n"
        f"Term: {account['term_label']} | Due Date: {account['due_date']} | Amount: Rs.{account['amount_due_inr']:.2f}\n"
        f"Ways to Pay: 1) School Office Counter (Cash/Card)  2) Simulated UPI Demo Link\n"
        f"Contact Guardian (Masked): {account['guardian_contact_masked']}"
    )
    return {"sms_text": sms_text, "printable_slip": printable_slip}


def log_parent_notice(account_id, channel, notice_text, db_path=None):
    """Save generated reminder notice text to parent_notices table (simulated log)."""
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    conn = get_connection(db_path)
    try:
        conn.execute(
            "INSERT INTO parent_notices (account_id, channel, notice_text, created_at) VALUES (?, ?, ?, ?)",
            (account_id, channel, notice_text, now),
        )
        conn.commit()
    finally:
        conn.close()
