from database import get_connection


def generate_weekly_failure_report(db_path=None):
    """
    Summarize casting warranty failures by defect zone, pattern code, and outlet 8-10 month cluster.
    Note: This summary supports engineering investigation and does not certify structural pressure safety.
    """
    conn = get_connection(db_path)
    try:
        rows = conn.execute(
            """
            SELECT c.defect_zone, c.months_in_field, c.claim_cost_inr, c.inspection_status, b.pattern_code
            FROM warranty_claims c
            JOIN casting_batches b ON b.id = c.batch_id
            """
        ).fetchall()

        total_claims = len(rows)
        total_cost = round(sum(r["claim_cost_inr"] for r in rows), 2)
        outlet_claims = [r for r in rows if r["defect_zone"] == "Outlet Flange"]
        outlet_8_10_cluster = sum(1 for r in outlet_claims if 8.0 <= r["months_in_field"] <= 10.0)

        by_pattern = {}
        for r in rows:
            p = r["pattern_code"]
            if p not in by_pattern:
                by_pattern[p] = {"pattern_code": p, "claim_count": 0, "cost_inr": 0.0}
            by_pattern[p]["claim_count"] += 1
            by_pattern[p]["cost_inr"] = round(by_pattern[p]["cost_inr"] + r["claim_cost_inr"], 2)

        return {
            "total_claims": total_claims,
            "total_cost_inr": total_cost,
            "outlet_flange_claims": len(outlet_claims),
            "outlet_8_10_month_cluster": outlet_8_10_cluster,
            "pattern_breakdown": sorted(by_pattern.values(), key=lambda x: x["claim_count"], reverse=True),
        }
    finally:
        conn.close()
