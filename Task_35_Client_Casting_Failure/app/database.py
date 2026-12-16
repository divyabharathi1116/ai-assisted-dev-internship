import os
import sqlite3

DEFAULT_DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "casting_failures.db")


def get_connection(db_path=None):
    """Open SQLite connection with foreign keys enabled."""
    target = db_path or os.environ.get("DATABASE_PATH", DEFAULT_DB_PATH)
    conn = sqlite3.connect(target)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db(db_path=None):
    """Create casting_batches and warranty_claims tables."""
    conn = get_connection(db_path)
    try:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS casting_batches (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                heat_number TEXT NOT NULL UNIQUE,
                pump_model TEXT NOT NULL,
                pattern_code TEXT NOT NULL,
                pouring_date TEXT NOT NULL,
                supplier_grade TEXT NOT NULL,
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS warranty_claims (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                claim_code TEXT NOT NULL UNIQUE,
                batch_id INTEGER NOT NULL,
                defect_zone TEXT NOT NULL,
                months_in_field REAL NOT NULL,
                claim_cost_inr REAL NOT NULL,
                inspection_status TEXT NOT NULL DEFAULT 'OPEN',
                suspected_factor TEXT NOT NULL DEFAULT 'Pending Metallurgical Review',
                image_filename TEXT NOT NULL DEFAULT '',
                notes TEXT NOT NULL DEFAULT '',
                reported_at TEXT NOT NULL,
                FOREIGN KEY (batch_id) REFERENCES casting_batches(id) ON DELETE CASCADE
            );
            """
        )
        conn.commit()
    finally:
        conn.close()
