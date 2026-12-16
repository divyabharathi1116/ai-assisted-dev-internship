import os
import sqlite3

DEFAULT_DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "school_fees.db")


def get_connection(db_path=None):
    """Open a SQLite connection with row access and foreign keys enabled."""
    target = db_path or os.environ.get("DATABASE_PATH", DEFAULT_DB_PATH)
    conn = sqlite3.connect(target)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db(db_path=None):
    """Create students/fees, receipts, and parent_notices tables."""
    conn = get_connection(db_path)
    try:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS fee_accounts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                admission_no TEXT NOT NULL UNIQUE,
                student_name TEXT NOT NULL,
                class_section TEXT NOT NULL,
                guardian_contact_masked TEXT NOT NULL,
                term_label TEXT NOT NULL,
                amount_due_inr REAL NOT NULL,
                due_date TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'UNPAID',
                updated_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS receipts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                receipt_no TEXT NOT NULL UNIQUE,
                account_id INTEGER NOT NULL,
                amount_paid_inr REAL NOT NULL,
                payment_mode TEXT NOT NULL,
                simulated_upi_ref TEXT NOT NULL,
                issued_at TEXT NOT NULL,
                FOREIGN KEY (account_id) REFERENCES fee_accounts(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS parent_notices (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                account_id INTEGER NOT NULL,
                channel TEXT NOT NULL,
                notice_text TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY (account_id) REFERENCES fee_accounts(id) ON DELETE CASCADE
            );
            """
        )
        conn.commit()
    finally:
        conn.close()
