"""Create and populate the fictional student SQLite database."""

from contextlib import closing

from database import DEFAULT_DB_PATH, create_tables, get_connection

SAMPLE_STUDENTS = [
    (1, "Aarav", "Computer Science", 20),
    (2, "Meera", "Computer Science", 22),
    (3, "Karthik", "Mathematics", 19),
    (4, "Neha", "Mathematics", 21),
    (5, "Rohan", "Physics", 23),
    (6, "Priya", "Physics", 20),
]

SAMPLE_COURSES = [
    (101, "Python Programming", 4),
    (102, "Database Systems", 3),
    (103, "Linear Algebra", 4),
    (104, "Quantum Basics", 3),
]

SAMPLE_ENROLLMENTS = [
    (1, 1, 101, 88.0),
    (2, 1, 102, 92.0),
    (3, 2, 101, 90.0),
    (4, 3, 103, 76.0),
    (5, 4, 103, 84.0),
    (6, 4, 102, 80.0),
    (7, 5, 104, 68.0),
    (8, 6, 104, 72.0),
]


def populate_database(db_path=DEFAULT_DB_PATH):
    """Recreate tables and insert fictional sample data using parameterized SQL."""
    create_tables(db_path)
    with closing(get_connection(db_path)) as conn:
        conn.executemany(
            "INSERT INTO Students (student_id, student_name, department, age) VALUES (?, ?, ?, ?)",
            SAMPLE_STUDENTS,
        )
        conn.executemany(
            "INSERT INTO Courses (course_id, course_name, credits) VALUES (?, ?, ?)",
            SAMPLE_COURSES,
        )
        conn.executemany(
            "INSERT INTO Enrollments (enrollment_id, student_id, course_id, marks) VALUES (?, ?, ?, ?)",
            SAMPLE_ENROLLMENTS,
        )
        conn.commit()
    return db_path


if __name__ == "__main__":
    db_file = populate_database()
    print(f"Created and populated fictional database at: {db_file}")
    print(
        f"Inserted {len(SAMPLE_STUDENTS)} students, "
        f"{len(SAMPLE_COURSES)} courses, and {len(SAMPLE_ENROLLMENTS)} enrollments."
    )
