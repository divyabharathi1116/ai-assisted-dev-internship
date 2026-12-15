"""SQLite database helper functions using parameterized queries."""

from contextlib import closing
from pathlib import Path
import sqlite3

DEFAULT_DB_PATH = Path(__file__).with_name("users.db")


class DuplicateUsernameError(Exception):
    """Raised when attempting to register an already-taken username."""


class DatabaseOperationError(Exception):
    """Raised when an internal database failure occurs without exposing details."""


def _connect(db_path=DEFAULT_DB_PATH):
    """Open a SQLite connection to the specified database path."""
    return sqlite3.connect(db_path)


def initialize_database(db_path=DEFAULT_DB_PATH):
    """Create the users table automatically if it does not already exist."""
    try:
        with closing(_connect(db_path)) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password_hash TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
            conn.commit()
    except sqlite3.Error as exc:
        raise DatabaseOperationError("Unable to initialize the database.") from exc


def create_user(username, password_hash, db_path=DEFAULT_DB_PATH):
    """Insert a new user record using a parameterized SQL query."""
    try:
        with closing(_connect(db_path)) as conn:
            conn.execute(
                "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                (username, password_hash),
            )
            conn.commit()
    except sqlite3.IntegrityError as exc:
        raise DuplicateUsernameError("Username already exists.") from exc
    except sqlite3.Error as exc:
        raise DatabaseOperationError("Unable to complete registration.") from exc


def get_user_by_username(username, db_path=DEFAULT_DB_PATH):
    """Fetch a user's id, username, and password_hash via a parameterized query."""
    try:
        with closing(_connect(db_path)) as conn:
            cursor = conn.execute(
                "SELECT id, username, password_hash FROM users WHERE username = ?",
                (username,),
            )
            row = cursor.fetchone()
            if row is None:
                return None
            return {"id": row[0], "username": row[1], "password_hash": row[2]}
    except sqlite3.Error as exc:
        raise DatabaseOperationError("Unable to process login request.") from exc
