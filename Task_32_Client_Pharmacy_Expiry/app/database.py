import os
import sqlite3

DEFAULT_DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pharmacy_expiry.db")


def get_connection(db_path=None):
    """Open a SQLite connection with foreign keys enabled."""
    target = db_path or os.environ.get("DATABASE_PATH", DEFAULT_DB_PATH)
    conn = sqlite3.connect(target)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db(db_path=None):
    """Initialize pharmacy stores, medicine batches, temperature logs, and transfers tables."""
    conn = get_connection(db_path)
    try:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS stores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                store_code TEXT NOT NULL UNIQUE,
                store_name TEXT NOT NULL,
                city_area TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS batches (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                store_id INTEGER NOT NULL,
                medicine_name TEXT NOT NULL,
                batch_number TEXT NOT NULL,
                expiry_date TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                unit_cost_inr REAL NOT NULL,
                cold_chain_required INTEGER NOT NULL DEFAULT 0,
                updated_at TEXT NOT NULL,
                UNIQUE(store_id, medicine_name, batch_number),
                FOREIGN KEY (store_id) REFERENCES stores(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS transfers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                from_store_id INTEGER NOT NULL,
                to_store_id INTEGER NOT NULL,
                batch_id INTEGER NOT NULL,
                quantity INTEGER NOT NULL,
                reason TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY (from_store_id) REFERENCES stores(id),
                FOREIGN KEY (to_store_id) REFERENCES stores(id),
                FOREIGN KEY (batch_id) REFERENCES batches(id)
            );

            CREATE TABLE IF NOT EXISTS temperature_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                store_id INTEGER NOT NULL,
                temperature_c REAL NOT NULL,
                status TEXT NOT NULL,
                recorded_at TEXT NOT NULL,
                FOREIGN KEY (store_id) REFERENCES stores(id)
            );
            """
        )

        # Seed 5 sample stores if empty (no real business PII)
        existing = conn.execute("SELECT COUNT(*) FROM stores").fetchone()[0]
        if existing == 0:
            stores = [
                ("ST-01", "MedCare Central", "RS Puram"),
                ("ST-02", "MedCare North", "Gandhipuram"),
                ("ST-03", "MedCare East", "Peelamedu"),
                ("ST-04", "MedCare South", "Ukkadam"),
                ("ST-05", "MedCare West", "Vadavalli"),
            ]
            conn.executemany(
                "INSERT INTO stores (store_code, store_name, city_area) VALUES (?, ?, ?)",
                stores,
            )
        conn.commit()
    finally:
        conn.close()
