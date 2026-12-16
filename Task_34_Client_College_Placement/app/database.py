import os
import sqlite3

DEFAULT_DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "college_placement.db")


def get_connection(db_path=None):
    """Open SQLite connection with foreign keys enabled."""
    target = db_path or os.environ.get("DATABASE_PATH", DEFAULT_DB_PATH)
    conn = sqlite3.connect(target)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db(db_path=None):
    """Initialize normalized student, placement drive, and drive registration tables."""
    conn = get_connection(db_path)
    try:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                roll_no TEXT NOT NULL UNIQUE,
                student_name TEXT NOT NULL,
                department TEXT NOT NULL,
                cgpa REAL NOT NULL,
                active_backlogs INTEGER NOT NULL DEFAULT 0,
                skills TEXT NOT NULL DEFAULT '',
                resume_link TEXT NOT NULL DEFAULT '',
                verification_status TEXT NOT NULL DEFAULT 'PENDING',
                verified_by TEXT NOT NULL DEFAULT '',
                updated_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS drives (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company_name TEXT NOT NULL,
                role_title TEXT NOT NULL,
                min_cgpa REAL NOT NULL,
                max_backlogs INTEGER NOT NULL,
                allowed_departments TEXT NOT NULL,
                drive_date TEXT NOT NULL,
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS drive_attendance (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                drive_id INTEGER NOT NULL,
                student_id INTEGER NOT NULL,
                attendance_status TEXT NOT NULL DEFAULT 'REGISTERED',
                updated_at TEXT NOT NULL,
                UNIQUE(drive_id, student_id),
                FOREIGN KEY (drive_id) REFERENCES drives(id) ON DELETE CASCADE,
                FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
            );
            """
        )
        conn.commit()
    finally:
        conn.close()
