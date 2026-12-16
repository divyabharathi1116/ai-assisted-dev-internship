from database import get_connection
from expiry_service import get_expiry_dashboard_items


def generate_weekly_report(db_path=None, reference_date=None):
    """Summarize expiry risk values by bucket, cold-chain alerts, and transfer totals."""
    items = get_expiry_dashboard_items(db_path=db_path, reference_date=reference_date)

    totals = {
        "total_batches": len(items),
        "expired_value_inr": 0.0,
        "critical_30_value_inr": 0.0,
        "warning_60_value_inr": 0.0,
        "watch_90_value_inr": 0.0,
        "safe_value_inr": 0.0,
        "at_risk_count": 0,
        "cold_chain_alerts": 0,
        "transfer_count": 0,
        "transferred_units": 0,
    }

    for item in items:
        val = item["stock_value_inr"]
        status = item["status"]
        if status == "EXPIRED":
            totals["expired_value_inr"] += val
            totals["at_risk_count"] += 1
        elif status == "CRITICAL_30":
            totals["critical_30_value_inr"] += val
            totals["at_risk_count"] += 1
        elif status == "WARNING_60":
            totals["warning_60_value_inr"] += val
            totals["at_risk_count"] += 1
        elif status == "WATCH_90":
            totals["watch_90_value_inr"] += val
        else:
            totals["safe_value_inr"] += val

    conn = get_connection(db_path)
    try:
        alert_row = conn.execute(
            "SELECT COUNT(*) AS cnt FROM temperature_logs WHERE status = 'OUT_OF_RANGE_ALERT'"
        ).fetchone()
        transfer_row = conn.execute(
            "SELECT COUNT(*) AS cnt, COALESCE(SUM(quantity), 0) AS units FROM transfers"
        ).fetchone()
        totals["cold_chain_alerts"] = alert_row["cnt"]
        totals["transfer_count"] = transfer_row["cnt"]
        totals["transferred_units"] = transfer_row["units"]
    finally:
        conn.close()

    for key in ("expired_value_inr", "critical_30_value_inr", "warning_60_value_inr", "watch_90_value_inr", "safe_value_inr"):
        totals[key] = round(totals[key], 2)

    return totals
