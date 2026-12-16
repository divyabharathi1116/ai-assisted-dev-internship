from datetime import datetime, timezone
from database import get_connection


def staff_verify_student(student_id, staff_name, role, cgpa=None, active_backlogs=None, status="VERIFIED", db_path=None):
    """
    Staff-only academic verification workflow.
    Rejects non-staff roles (such as 'STUDENT') from approving or verifying records.
    """
    if str(role).strip().upper() != "STAFF":
        raise PermissionError("Only Placement Staff can verify CGPA, backlogs, or academic verification status.")

    clean_staff = str(staff_name or "").strip()
    if not clean_staff:
        raise ValueError("Staff reviewer name is required for audit logging.")

    if status not in ("VERIFIED", "REJECTED", "PENDING"):
        raise ValueError("Invalid verification status.")

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    conn = get_connection(db_path)
    try:
        student = conn.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone()
        if student is None:
            raise ValueError("Student record not found.")

        new_cgpa = student["cgpa"] if cgpa is None else round(float(cgpa), 2)
        new_backlogs = student["active_backlogs"] if active_backlogs is None else int(active_backlogs)

        if new_cgpa < 0 or new_cgpa > 10:
            raise ValueError("CGPA must be between 0.0 and 10.0.")
        if new_backlogs < 0:
            raise ValueError("Active backlogs cannot be negative.")

        conn.execute(
            """
            UPDATE students
            SET cgpa = ?, active_backlogs = ?, verification_status = ?, verified_by = ?, updated_at = ?
            WHERE id = ?
            """,
            (new_cgpa, new_backlogs, status, clean_staff, now, student_id),
        )
        conn.commit()
    finally:
        conn.close()
