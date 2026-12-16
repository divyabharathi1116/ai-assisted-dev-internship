from datetime import datetime, timezone
from database import get_connection


def transfer_batch_stock(batch_id, to_store_code, transfer_qty, reason, db_path=None):
    """
    Move near-expiry stock from its current store to a faster-moving store inside SQLite transaction.
    Creates or merges the target batch record and inserts an audit entry in transfers.
    """
    try:
        qty = int(transfer_qty)
    except (TypeError, ValueError):
        raise ValueError("Transfer quantity must be a whole number.")

    if qty <= 0:
        raise ValueError("Transfer quantity must be greater than zero.")

    clean_reason = str(reason or "").strip() or "Near-expiry stock rebalancing"
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    conn = get_connection(db_path)
    try:
        batch = conn.execute("SELECT * FROM batches WHERE id = ?", (batch_id,)).fetchone()
        if batch is None:
            raise ValueError("Selected batch does not exist.")

        dest_store = conn.execute(
            "SELECT id, store_code FROM stores WHERE store_code = ?",
            (to_store_code,),
        ).fetchone()
        if dest_store is None:
            raise ValueError(f"Destination store '{to_store_code}' not found.")

        if dest_store["id"] == batch["store_id"]:
            raise ValueError("Destination store must differ from source store.")

        if qty > batch["quantity"]:
            raise ValueError(f"Cannot transfer {qty} units; only {batch['quantity']} units available.")

        new_source_qty = batch["quantity"] - qty
        conn.execute(
            "UPDATE batches SET quantity = ?, updated_at = ? WHERE id = ?",
            (new_source_qty, now, batch["id"]),
        )

        target_batch = conn.execute(
            """
            SELECT id, quantity FROM batches
            WHERE store_id = ? AND LOWER(medicine_name) = ? AND LOWER(batch_number) = ?
            """,
            (dest_store["id"], batch["medicine_name"].lower(), batch["batch_number"].lower()),
        ).fetchone()

        if target_batch is not None:
            conn.execute(
                "UPDATE batches SET quantity = ?, updated_at = ? WHERE id = ?",
                (target_batch["quantity"] + qty, now, target_batch["id"]),
            )
        else:
            conn.execute(
                """
                INSERT INTO batches (
                    store_id, medicine_name, batch_number, expiry_date,
                    quantity, unit_cost_inr, cold_chain_required, updated_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    dest_store["id"],
                    batch["medicine_name"],
                    batch["batch_number"],
                    batch["expiry_date"],
                    qty,
                    batch["unit_cost_inr"],
                    batch["cold_chain_required"],
                    now,
                ),
            )

        conn.execute(
            """
            INSERT INTO transfers (from_store_id, to_store_id, batch_id, quantity, reason, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (batch["store_id"], dest_store["id"], batch["id"], qty, clean_reason, now),
        )
        conn.commit()
        return {
            "transferred_qty": qty,
            "remaining_source_qty": new_source_qty,
            "medicine_name": batch["medicine_name"],
            "to_store_code": dest_store["store_code"],
        }
    finally:
        conn.close()


def list_transfers(limit=20, db_path=None):
    """Return recent inter-store batch transfers for audit visibility."""
    conn = get_connection(db_path)
    try:
        rows = conn.execute(
            """
            SELECT t.id, s_from.store_code AS from_store, s_to.store_code AS to_store,
                   b.medicine_name, b.batch_number, t.quantity, t.reason, t.created_at
            FROM transfers t
            JOIN stores s_from ON s_from.id = t.from_store_id
            JOIN stores s_to ON s_to.id = t.to_store_id
            JOIN batches b ON b.id = t.batch_id
            ORDER BY t.id DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()
