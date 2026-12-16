import csv
import io
from datetime import datetime, timezone
from database import get_connection

REQUIRED_COLUMNS = ("admission_no", "student_name", "class_section", "guardian_contact_masked", "term_label", "amount_due_inr", "due_date")


def mask_contact(raw_contact):
    """Minimize guardian contact exposure by storing only last 4 digits masked."""
    digits = "".join(ch for ch in str(raw_contact) if ch.isdigit())
    if len(digits) < 4:
        return "XXXX"
    return "XXXXXX" + digits[-4:]


def import_fee_accounts_csv(csv_text, db_path=None):
    """Import student term fee records with strict validation and duplicate checks."""
    reader = csv.DictReader(io.StringIO(csv_text.strip()))
    if not reader.fieldnames:
        return {"inserted": 0, "duplicates_skipped": 0, "errors": ["CSV content is empty."]}

    missing_cols = [c for c in REQUIRED_COLUMNS if c not in reader.fieldnames]
    if missing_cols:
        return {"inserted": 0, "duplicates_skipped": 0, "errors": [f"Missing columns: {', '.join(missing_cols)}"]}

    inserted = 0
    duplicates_skipped = 0
    errors = []
    seen_adm = set()
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    conn = get_connection(db_path)
    try:
        for idx, row in enumerate(reader, start=2):
            missing = [c for c in REQUIRED_COLUMNS if str(row.get(c, "")).strip() == ""]
            if missing:
                errors.append(f"Row {idx}: missing fields ({', '.join(missing)}).")
                continue

            adm = str(row["admission_no"]).strip().upper()
            try:
                amount = float(str(row["amount_due_inr"]).strip())
                if amount <= 0:
                    errors.append(f"Row {idx}: amount_due_inr must be greater than zero.")
                    continue
            except ValueError:
                errors.append(f"Row {idx}: invalid amount_due_inr '{row['amount_due_inr']}'.")
                continue

            due_date = str(row["due_date"]).strip()
            try:
                datetime.strptime(due_date, "%Y-%m-%d")
            except ValueError:
                errors.append(f"Row {idx}: invalid due_date '{due_date}' (use YYYY-MM-DD).")
                continue

            status = str(row.get("status", "UNPAID")).strip().upper()
            if status not in ("UNPAID", "OVERDUE", "PAID"):
                status = "UNPAID"

            if adm in seen_adm:
                duplicates_skipped += 1
                continue
            seen_adm.add(adm)

            existing = conn.execute("SELECT id FROM fee_accounts WHERE admission_no = ?", (adm,)).fetchone()
            if existing is not None:
                duplicates_skipped += 1
                continue

            conn.execute(
                """
                INSERT INTO fee_accounts (
                    admission_no, student_name, class_section, guardian_contact_masked,
                    term_label, amount_due_inr, due_date, status, updated_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    adm,
                    str(row["student_name"]).strip(),
                    str(row["class_section"]).strip(),
                    mask_contact(row["guardian_contact_masked"]),
                    str(row["term_label"]).strip(),
                    round(amount, 2),
                    due_date,
                    status,
                    now,
                ),
            )
            inserted += 1

        conn.commit()
    finally:
        conn.close()

    return {"inserted": inserted, "duplicates_skipped": duplicates_skipped, "errors": errors}


def list_fee_accounts(status_filter=None, search_query=None, db_path=None):
    """List student fee accounts with optional status or admission/name filter."""
    conn = get_connection(db_path)
    try:
        query = "SELECT * FROM fee_accounts WHERE 1=1"
        params = []
        if status_filter and status_filter != "ALL":
            query += " AND status = ?"
            params.append(status_filter)
        if search_query:
            query += " AND (LOWER(student_name) LIKE ? OR LOWER(admission_no) LIKE ?)"
            like = f"%{search_query.strip().lower()}%"
            params.extend([like, like])
        query += " ORDER BY id ASC"
        return [dict(r) for r in conn.execute(query, params).fetchall()]
    finally:
        conn.close()


def get_fee_summary(db_path=None):
    """Return counts and status percentages for dashboard KPI visibility."""
    conn = get_connection(db_path)
    try:
        rows = conn.execute("SELECT status, amount_due_inr FROM fee_accounts").fetchall()
        total = len(rows)
        paid = sum(1 for r in rows if r["status"] == "PAID")
        overdue = sum(1 for r in rows if r["status"] == "OVERDUE")
        unpaid = sum(1 for r in rows if r["status"] == "UNPAID")
        pending_amount = round(sum(r["amount_due_inr"] for r in rows if r["status"] != "PAID"), 2)
        return {
            "total_accounts": total,
            "paid_count": paid,
            "unpaid_count": unpaid,
            "overdue_count": overdue,
            "pending_amount_inr": pending_amount,
        }
    finally:
        conn.close()


def export_fee_ledger_csv(db_path=None):
    """Export all fee accounts into a downloadable CSV string."""
    accounts = list_fee_accounts(db_path=db_path)
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["admission_no", "student_name", "class_section", "guardian_contact_masked", "term_label", "amount_due_inr", "due_date", "status"])
    for a in accounts:
        writer.writerow([
            a["admission_no"],
            a["student_name"],
            a["class_section"],
            a["guardian_contact_masked"],
            a["term_label"],
            f"{a['amount_due_inr']:.2f}",
            a["due_date"],
            a["status"],
        ])
    return buf.getvalue()
