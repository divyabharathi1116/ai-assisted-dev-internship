"""Database connection and schema helper for Task 15 SQL analysis."""

from contextlib import closing
from pathlib import Path
import sqlite3

DEFAULT_DB_PATH = Path(__file__).with_name("student_records.db")


def get_connection(db_path=DEFAULT_DB_PATH):
    """Return a SQLite connection with foreign keys enabled and Row factory set."""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def create_tables(db_path=DEFAULT_DB_PATH):
    """Create Students, Courses, and Enrollments tables cleanly."""
    with closing(get_connection(db_path)) as conn:
        conn.executescript(
            """
            DROP TABLE IF EXISTS Enrollments;
            DROP TABLE IF EXISTS Courses;
            DROP TABLE IF EXISTS Students;

            CREATE TABLE Students (
                student_id INTEGER PRIMARY KEY,
                student_name TEXT NOT NULL,
                department TEXT NOT NULL,
                age INTEGER NOT NULL
            );

            CREATE TABLE Courses (
                course_id INTEGER PRIMARY KEY,
                course_name TEXT NOT NULL,
                credits INTEGER NOT NULL
            );

            CREATE TABLE Enrollments (
                enrollment_id INTEGER PRIMARY KEY,
                student_id INTEGER NOT NULL,
                course_id INTEGER NOT NULL,
                marks REAL NOT NULL,
                FOREIGN KEY (student_id) REFERENCES Students(student_id),
                FOREIGN KEY (course_id) REFERENCES Courses(course_id)
            );
            """
        )
        conn.commit()
