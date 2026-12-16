import csv
import io
from datetime import datetime, timezone
from database import get_connection

REQUIRED_COLUMNS = ("store_code", "medicine_name", "batch_number", "expiry_date", "quantity", "unit_cost_inr")


def validate_csv_row(row, row_num):
    """Validate one CSV dictionary row. Returns (cleaned_row, error_message_or_none)."""
    for col in REQUIRED_COLUMNS:
        if col not in row or str(row.get(col, "")).strip() == "":
            return None, f"Row {row_num}: missing required field '{col}'."

    expiry_raw = str(row["expiry_date"]).strip()
    try:
        datetime.strptime(expiry_raw, "%Y-%m-%d")
    except ValueError:
        return None, f"Row {row_num}: invalid expiry_date '{expiry_raw}' (expected YYYY-MM-DD)."

    try:
        quantity = int(str(row["quantity"]).strip())
        if quantity <= 0:
            return None, f"Row {row_num}: quantity must be positive."
    except ValueError:
        return None, f"Row {row_num}: invalid quantity '{row['quantity']}'."

    try:
        unit_cost = float(str(row["unit_cost_inr"]).strip())
        if unit_cost <= 0:
            return None, f"Row {row_num}: unit_cost_inr must be positive."
    except ValueError:
        return None, f"Row {row_num}: invalid unit_cost_inr '{row['unit_cost_inr']}'."

    cold_flag = str(row.get("cold_chain_required", "0")).strip().lower() in ("1", "true", "yes")

    return {
        "store_code": str(row["store_code"]).strip(),
        "medicine_name": str(row["medicine_name"]).strip(),
        "batch_number": str(row["batch_number"]).strip(),
        "expiry_date": expiry_raw,
        "quantity": quantity,
        "unit_cost_inr": round(unit_cost, 2),
        "cold_chain_required": 1 if cold_flag else 0,
    }, None


def import_batches_from_csv(csv_text, db_path=None):
    """
    Parse CSV text and insert valid medicine batches into SQLite.
    Handles duplicate batches in the CSV or DB, invalid dates, and missing fields safely.
    """
    reader = csv.DictReader(io.StringIO(csv_text.strip()))
    if not reader.fieldnames:
        return {"inserted": 0, "duplicates_skipped": 0, "errors": ["CSV file is empty or missing headers."]}

    missing_headers = [c for c in REQUIRED_COLUMNS if c not in reader.fieldnames]
    if missing_headers:
        return {
            "inserted": 0,
            "duplicates_skipped": 0,
            "errors": [f"Missing required CSV headers: {', '.join(missing_headers)}"],
        }

    inserted = 0
    duplicates_skipped = 0
    errors = []
    seen_in_file = set()
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    conn = get_connection(db_path)
    try:
        store_rows = conn.execute("SELECT id, store_code FROM stores").fetchall()
        store_map = {r["store_code"]: r["id"] for r in store_rows}

        for idx, raw_row in enumerate(reader, start=2):
            cleaned, err = validate_csv_row(raw_row, idx)
            if err:
                errors.append(err)
                continue

            store_id = store_map.get(cleaned["store_code"])
            if store_id is None:
                errors.append(f"Row {idx}: unknown store_code '{cleaned['store_code']}'.")
                continue

            dedup_key = (store_id, cleaned["medicine_name"].lower(), cleaned["batch_number"].lower())
            if dedup_key in seen_in_file:
                duplicates_skipped += 1
                continue
            seen_in_file.add(dedup_key)

            existing = conn.execute(
                """
                SELECT id FROM batches
                WHERE store_id = ? AND LOWER(medicine_name) = ? AND LOWER(batch_number) = ?
                """,
                (store_id, cleaned["medicine_name"].lower(), cleaned["batch_number"].lower()),
            ).fetchone()
            if existing is not None:
                duplicates_skipped += 1
                continue

            conn.execute(
                """
                INSERT INTO batches (
                    store_id, medicine_name, batch_number, expiry_date,
                    quantity, unit_cost_inr, cold_chain_required, updated_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    store_id,
                    cleaned["medicine_name"],
                    cleaned["batch_number"],
                    cleaned["expiry_date"],
                    cleaned["quantity"],
                    cleaned["unit_cost_inr"],
                    cleaned["cold_chain_required"],
                    now,
                ),
            )
            inserted += 1

        conn.commit()
    finally:
        conn.close()

    return {
        "inserted": inserted,
        "duplicates_skipped": duplicates_skipped,
        "errors": errors,
    }
