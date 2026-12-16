from datetime import date, datetime, timezone
from database import get_connection


def classify_expiry_status(expiry_date_str, reference_date=None):
    """Classify a batch as EXPIRED, CRITICAL_30, WARNING_60, WATCH_90, or SAFE."""
    today = reference_date or date.today()
    exp = datetime.strptime(expiry_date_str, "%Y-%m-%d").date()
    days_left = (exp - today).days

    if days_left < 0:
        return "EXPIRED", days_left
    if days_left <= 30:
        return "CRITICAL_30", days_left
    if days_left <= 60:
        return "WARNING_60", days_left
    if days_left <= 90:
        return "WATCH_90", days_left
    return "SAFE", days_left


def get_expiry_dashboard_items(db_path=None, reference_date=None, store_filter=None):
    """Return enriched medicine batches with days left, stock value (INR), and alert tier."""
    conn = get_connection(db_path)
    try:
        query = """
            SELECT b.id, b.store_id, s.store_code, s.store_name, b.medicine_name,
                   b.batch_number, b.expiry_date, b.quantity, b.unit_cost_inr,
                   b.cold_chain_required
            FROM batches b
            JOIN stores s ON s.id = b.store_id
        """
        params = []
        if store_filter:
            query += " WHERE s.store_code = ?"
            params.append(store_filter)
        query += " ORDER BY b.expiry_date ASC, b.id ASC"

        rows = conn.execute(query, params).fetchall()
        items = []
        for r in rows:
            status, days_left = classify_expiry_status(r["expiry_date"], reference_date=reference_date)
            stock_value = round(r["quantity"] * r["unit_cost_inr"], 2)
            items.append(
                {
                    "id": r["id"],
                    "store_id": r["store_id"],
                    "store_code": r["store_code"],
                    "store_name": r["store_name"],
                    "medicine_name": r["medicine_name"],
                    "batch_number": r["batch_number"],
                    "expiry_date": r["expiry_date"],
                    "quantity": r["quantity"],
                    "unit_cost_inr": r["unit_cost_inr"],
                    "stock_value_inr": stock_value,
                    "cold_chain_required": bool(r["cold_chain_required"]),
                    "status": status,
                    "days_left": days_left,
                }
            )
        return items
    finally:
        conn.close()


def record_simulated_fridge_reading(store_code, temperature_c, db_path=None):
    """
    Validate and store a simulated cold-chain reading.
    Safe fridge band is strictly 2.0 C to 8.0 C inclusive.
    """
    try:
        temp = float(temperature_c)
    except (TypeError, ValueError):
        raise ValueError("Temperature must be a valid number in degrees Celsius.")

    if temp < 2.0 or temp > 8.0:
        status = "OUT_OF_RANGE_ALERT"
    else:
        status = "NORMAL_2_TO_8C"

    conn = get_connection(db_path)
    try:
        store = conn.execute("SELECT id FROM stores WHERE store_code = ?", (store_code,)).fetchone()
        if store is None:
            raise ValueError(f"Unknown store code '{store_code}'.")
        now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
        conn.execute(
            "INSERT INTO temperature_logs (store_id, temperature_c, status, recorded_at) VALUES (?, ?, ?, ?)",
            (store["id"], round(temp, 2), status, now),
        )
        conn.commit()
        return {"store_code": store_code, "temperature_c": round(temp, 2), "status": status, "recorded_at": now}
    finally:
        conn.close()


def list_temperature_logs(limit=10, db_path=None):
    """Return latest simulated cold-chain fridge readings."""
    conn = get_connection(db_path)
    try:
        rows = conn.execute(
            """
            SELECT t.id, s.store_code, s.store_name, t.temperature_c, t.status, t.recorded_at
            FROM temperature_logs t
            JOIN stores s ON s.id = t.store_id
            ORDER BY t.id DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def build_mock_whatsapp_preview(items):
    """Build a simulated WhatsApp alert preview (no real message sent)."""
    at_risk = [item for item in items if item["status"] in ("EXPIRED", "CRITICAL_30", "WARNING_60")][:5]
    if not at_risk:
        return "SIMULATED WHATSAPP PREVIEW: No batches expiring within 60 days."

    lines = ["SIMULATED WHATSAPP EXPIRY ALERT (Preview Only - Not Sent):"]
    for item in at_risk:
        lines.append(
            f"- [{item['store_code']}] {item['medicine_name']} (Batch {item['batch_number']}) "
            f"exp {item['expiry_date']} | Qty {item['quantity']} | Value Rs.{item['stock_value_inr']:.2f}"
        )
    return "\n".join(lines)
