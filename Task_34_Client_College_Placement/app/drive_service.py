from datetime import datetime, timezone
from database import get_connection


def create_drive(data, db_path=None):
    """Create a campus placement drive with explicit eligibility thresholds."""
    company = str(data.get("company_name", "")).strip()
    role = str(data.get("role_title", "")).strip()
    depts = str(data.get("allowed_departments", "")).strip().upper()
    drive_date = str(data.get("drive_date", "")).strip()

    if not company or not role or not depts or not drive_date:
        raise ValueError("Company, role, allowed departments, and drive date are required.")

    try:
        datetime.strptime(drive_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Drive date must follow YYYY-MM-DD.")

    min_cgpa = float(data.get("min_cgpa", 0))
    max_backlogs = int(data.get("max_backlogs", 0))
    if min_cgpa < 0 or min_cgpa > 10 or max_backlogs < 0:
        raise ValueError("Invalid CGPA or backlog threshold.")

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    conn = get_connection(db_path)
    try:
        cur = conn.execute(
            """
            INSERT INTO drives (company_name, role_title, min_cgpa, max_backlogs, allowed_departments, drive_date, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (company, role, round(min_cgpa, 2), max_backlogs, depts, drive_date, now),
        )
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()


def list_drives(db_path=None):
    """List all placement drives ordered newest first."""
    conn = get_connection(db_path)
    try:
        return [dict(r) for r in conn.execute("SELECT * FROM drives ORDER BY id DESC").fetchall()]
    finally:
        conn.close()


def get_drive(drive_id, db_path=None):
    """Fetch one placement drive by ID."""
    conn = get_connection(db_path)
    try:
        row = conn.execute("SELECT * FROM drives WHERE id = ?", (drive_id,)).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def record_drive_attendance(drive_id, student_id, attendance_status, db_path=None):
    """Mark REGISTERED, ATTENDED, or ABSENT for an eligible/shortlisted student."""
    status = str(attendance_status).strip().upper()
    if status not in ("REGISTERED", "ATTENDED", "ABSENT"):
        raise ValueError("Attendance status must be REGISTERED, ATTENDED, or ABSENT.")

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    conn = get_connection(db_path)
    try:
        conn.execute(
            """
            INSERT INTO drive_attendance (drive_id, student_id, attendance_status, updated_at)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(drive_id, student_id)
            DO UPDATE SET attendance_status = excluded.attendance_status, updated_at = excluded.updated_at
            """,
            (drive_id, student_id, status, now),
        )
        conn.commit()
    finally:
        conn.close()


def list_drive_attendance(drive_id, db_path=None):
    """Return attendance map keyed by student_id for a drive."""
    conn = get_connection(db_path)
    try:
        rows = conn.execute(
            "SELECT student_id, attendance_status FROM drive_attendance WHERE drive_id = ?",
            (drive_id,),
        ).fetchall()
        return {r["student_id"]: r["attendance_status"] for r in rows}
    finally:
        conn.close()
