import csv
import io
from datetime import datetime, timezone
from database import get_connection

VALID_DEPARTMENTS = ("CSE", "IT", "ECE", "EEE", "MECH", "CIVIL")


def create_or_import_student(data, db_path=None):
    """Insert a new unverified student record. Verification starts strictly as PENDING."""
    roll_no = str(data.get("roll_no", "")).strip().upper()
    name = str(data.get("student_name", "")).strip()
    dept = str(data.get("department", "")).strip().upper()

    if not roll_no or not name:
        raise ValueError("Roll number and student name are required.")
    if dept not in VALID_DEPARTMENTS:
        raise ValueError(f"Department must be one of: {', '.join(VALID_DEPARTMENTS)}.")

    try:
        cgpa = float(data.get("cgpa", ""))
        if cgpa < 0 or cgpa > 10:
            raise ValueError("CGPA must be between 0.0 and 10.0.")
    except (TypeError, ValueError) as exc:
        if "CGPA must be between" in str(exc):
            raise
        raise ValueError("CGPA must be a valid number (0.0 - 10.0).")

    try:
        backlogs = int(data.get("active_backlogs", 0))
        if backlogs < 0:
            raise ValueError("Active backlogs cannot be negative.")
    except (TypeError, ValueError) as exc:
        if "cannot be negative" in str(exc):
            raise
        raise ValueError("Active backlogs must be a whole number.")

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    conn = get_connection(db_path)
    try:
        existing = conn.execute("SELECT id FROM students WHERE roll_no = ?", (roll_no,)).fetchone()
        if existing is not None:
            raise ValueError(f"Roll number '{roll_no}' already exists.")

        # Notice: Even if caller passes verification_status='VERIFIED', new rows always start PENDING.
        cur = conn.execute(
            """
            INSERT INTO students (
                roll_no, student_name, department, cgpa, active_backlogs,
                skills, resume_link, verification_status, verified_by, updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, 'PENDING', '', ?)
            """,
            (
                roll_no,
                name,
                dept,
                round(cgpa, 2),
                backlogs,
                str(data.get("skills", "")).strip(),
                str(data.get("resume_link", "")).strip(),
                now,
            ),
        )
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()


def update_student_self_profile(student_id, skills, resume_link, db_path=None):
    """
    Allow a student to update ONLY skills and resume link.
    Protected academic fields (cgpa, backlogs, verification_status) cannot be edited by student role.
    """
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    conn = get_connection(db_path)
    try:
        row = conn.execute("SELECT id FROM students WHERE id = ?", (student_id,)).fetchone()
        if row is None:
            raise ValueError("Student record not found.")

        conn.execute(
            "UPDATE students SET skills = ?, resume_link = ?, updated_at = ? WHERE id = ?",
            (str(skills or "").strip(), str(resume_link or "").strip(), now, student_id),
        )
        conn.commit()
    finally:
        conn.close()


def import_students_csv(csv_text, db_path=None):
    """Bulk-import fictional student rows from CSV with validation."""
    reader = csv.DictReader(io.StringIO(csv_text.strip()))
    if not reader.fieldnames:
        return {"inserted": 0, "errors": ["CSV is empty."]}

    inserted = 0
    errors = []
    for idx, row in enumerate(reader, start=2):
        try:
            create_or_import_student(row, db_path=db_path)
            inserted += 1
        except ValueError as exc:
            errors.append(f"Row {idx}: {exc}")
    return {"inserted": inserted, "errors": errors}


def list_students(dept_filter=None, verified_only=False, db_path=None):
    """Return students sorted by roll_no."""
    conn = get_connection(db_path)
    try:
        query = "SELECT * FROM students WHERE 1=1"
        params = []
        if dept_filter and dept_filter != "ALL":
            query += " AND department = ?"
            params.append(dept_filter)
        if verified_only:
            query += " AND verification_status = 'VERIFIED'"
        query += " ORDER BY roll_no ASC"
        return [dict(r) for r in conn.execute(query, params).fetchall()]
    finally:
        conn.close()
