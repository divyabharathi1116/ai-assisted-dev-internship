"""SQLite database helpers for the Student Study Planner."""

from contextlib import closing
from pathlib import Path
import sqlite3

DEFAULT_DB_PATH = Path(__file__).with_name("study_planner.db")


class DuplicateEmailError(Exception):
    """Raised when registering an email address that is already in use."""


class DatabaseError(Exception):
    """Raised on internal SQLite failures without leaking raw details."""


def get_connection(db_path=DEFAULT_DB_PATH):
    """Open a SQLite connection with Row access and foreign keys enabled."""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db(db_path=DEFAULT_DB_PATH):
    """Create users and study_tasks tables automatically."""
    try:
        with closing(get_connection(db_path)) as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    full_name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    password_hash TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );

                CREATE TABLE IF NOT EXISTS study_tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    title TEXT NOT NULL,
                    subject TEXT NOT NULL,
                    priority TEXT NOT NULL DEFAULT 'Medium',
                    due_date TEXT NOT NULL DEFAULT '',
                    completed INTEGER NOT NULL DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                );
                """
            )
            conn.commit()
    except sqlite3.Error as exc:
        raise DatabaseError("Unable to initialize the database.") from exc


def create_user(full_name, email, password_hash, db_path=DEFAULT_DB_PATH):
    """Insert a new user using parameterized SQL and return its ID."""
    try:
        with closing(get_connection(db_path)) as conn:
            cursor = conn.execute(
                "INSERT INTO users (full_name, email, password_hash) VALUES (?, ?, ?)",
                (full_name, email, password_hash),
            )
            conn.commit()
            return cursor.lastrowid
    except sqlite3.IntegrityError as exc:
        raise DuplicateEmailError("An account with this email already exists.") from exc
    except sqlite3.Error as exc:
        raise DatabaseError("Unable to create user account.") from exc


def get_user_by_email(email, db_path=DEFAULT_DB_PATH):
    """Fetch a user row by normalized email address."""
    try:
        with closing(get_connection(db_path)) as conn:
            row = conn.execute(
                "SELECT id, full_name, email, password_hash FROM users WHERE email = ?",
                (email,),
            ).fetchone()
            return dict(row) if row else None
    except sqlite3.Error as exc:
        raise DatabaseError("Unable to look up account.") from exc


def get_user_by_id(user_id, db_path=DEFAULT_DB_PATH):
    """Fetch safe public user fields by user ID."""
    try:
        with closing(get_connection(db_path)) as conn:
            row = conn.execute(
                "SELECT id, full_name, email FROM users WHERE id = ?",
                (user_id,),
            ).fetchone()
            return dict(row) if row else None
    except sqlite3.Error as exc:
        raise DatabaseError("Unable to look up user session.") from exc
