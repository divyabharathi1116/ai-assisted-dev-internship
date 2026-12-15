"""Execute and verify all ten SQL queries against the fictional student database."""

import argparse
from contextlib import closing

from create_database import populate_database
from database import DEFAULT_DB_PATH, get_connection


def print_rows(title, rows):
    """Display query title and formatted rows in a readable table."""
    print(f"\n=== {title} ===")
    if not rows:
        print("(No rows returned)")
        return

    headers = list(rows[0].keys())
    widths = {
        col: max(len(col), *(len(str(row[col])) for row in rows))
        for col in headers
    }

    header_line = " | ".join(col.ljust(widths[col]) for col in headers)
    separator = "-+-".join("-" * widths[col] for col in headers)
    print(header_line)
    print(separator)
    for row in rows:
        print(" | ".join(str(row[col]).ljust(widths[col]) for col in headers))


def run_all_queries(
    department="Computer Science",
    min_age=20,
    min_avg=75.0,
    db_path=DEFAULT_DB_PATH,
):
    """Execute all 10 SQL queries using parameterized SQL for user-supplied filters."""
    populate_database(db_path)

    queries = [
        (
            "Query 1: Display all students",
            """
            SELECT s.student_id, s.student_name, s.department, s.age
            FROM Students AS s
            ORDER BY s.student_id ASC
            """,
            (),
        ),
        (
            f"Query 2: Students in department = '{department}'",
            """
            SELECT s.student_id, s.student_name, s.department, s.age
            FROM Students AS s
            WHERE s.department = ?
            ORDER BY s.student_id ASC
            """,
            (department,),
        ),
        (
            f"Query 3: Students older than age {min_age}",
            """
            SELECT s.student_id, s.student_name, s.department, s.age
            FROM Students AS s
            WHERE s.age > ?
            ORDER BY s.age ASC, s.student_id ASC
            """,
            (min_age,),
        ),
        (
            "Query 4: Students in alphabetical order",
            """
            SELECT s.student_id, s.student_name, s.department, s.age
            FROM Students AS s
            ORDER BY s.student_name ASC
            """,
            (),
        ),
        (
            "Query 5: Average marks across all enrollments",
            """
            SELECT ROUND(AVG(e.marks), 2) AS average_marks
            FROM Enrollments AS e
            """,
            (),
        ),
        (
            "Query 6: Highest marks across all enrollments",
            """
            SELECT MAX(e.marks) AS highest_marks
            FROM Enrollments AS e
            """,
            (),
        ),
        (
            "Query 7: Join Students and Enrollments",
            """
            SELECT s.student_id, s.student_name, e.course_id, e.marks
            FROM Students AS s
            INNER JOIN Enrollments AS e ON s.student_id = e.student_id
            ORDER BY e.enrollment_id ASC
            """,
            (),
        ),
        (
            "Query 8: Join Students, Courses, and Enrollments",
            """
            SELECT s.student_name, s.department, c.course_name, c.credits, e.marks
            FROM Enrollments AS e
            INNER JOIN Students AS s ON e.student_id = s.student_id
            INNER JOIN Courses AS c ON e.course_id = c.course_id
            ORDER BY e.enrollment_id ASC
            """,
            (),
        ),
        (
            "Query 9: Average marks per department (GROUP BY)",
            """
            SELECT s.department, COUNT(e.enrollment_id) AS total_enrollments, ROUND(AVG(e.marks), 2) AS avg_marks
            FROM Students AS s
            INNER JOIN Enrollments AS e ON s.student_id = e.student_id
            GROUP BY s.department
            ORDER BY avg_marks DESC
            """,
            (),
        ),
        (
            f"Query 10: Departments with average marks > {min_avg} (HAVING)",
            """
            SELECT s.department, ROUND(AVG(e.marks), 2) AS avg_marks
            FROM Students AS s
            INNER JOIN Enrollments AS e ON s.student_id = e.student_id
            GROUP BY s.department
            HAVING AVG(e.marks) > ?
            ORDER BY avg_marks DESC
            """,
            (min_avg,),
        ),
    ]

    results = {}
    with closing(get_connection(db_path)) as conn:
        for idx, (title, sql, params) in enumerate(queries, start=1):
            rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
            results[idx] = rows
            print_rows(title, rows)
    return results


def main():
    """Parse optional filter arguments and execute all 10 queries."""
    parser = argparse.ArgumentParser(description="Run 10 SQL queries on the fictional student DB.")
    parser.add_argument("--department", default="Computer Science", help="Department filter for Query 2")
    parser.add_argument("--min-age", type=int, default=20, help="Minimum age threshold for Query 3")
    parser.add_argument("--min-avg", type=float, default=75.0, help="Average threshold for Query 10")
    args = parser.parse_args()

    run_all_queries(department=args.department, min_age=args.min_age, min_avg=args.min_avg)


if __name__ == "__main__":
    main()
