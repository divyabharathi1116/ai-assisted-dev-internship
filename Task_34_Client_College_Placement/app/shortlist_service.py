import csv
import io
from database import get_connection
from drive_service import list_drive_attendance


def evaluate_student_for_drive(student, drive):
    """
    Transparent, explainable eligibility evaluation using strictly academic & verification criteria.
    Never uses protected or irrelevant attributes (gender, age, caste, income, home address).
    Returns (is_eligible: bool, explanation: str).
    """
    reasons = []
    allowed = [d.strip().upper() for d in drive["allowed_departments"].split(",") if d.strip()]

    if student["verification_status"] != "VERIFIED":
        reasons.append(f"Verification status is {student['verification_status']} (must be STAFF VERIFIED)")
    if student["department"] not in allowed:
        reasons.append(f"Department {student['department']} not in allowed [{', '.join(allowed)}]")
    if student["cgpa"] < drive["min_cgpa"]:
        reasons.append(f"CGPA {student['cgpa']:.2f} < minimum {drive['min_cgpa']:.2f}")
    if student["active_backlogs"] > drive["max_backlogs"]:
        reasons.append(f"Backlogs {student['active_backlogs']} > maximum {drive['max_backlogs']}")

    if not reasons:
        return True, (
            f"ELIGIBLE: Staff-verified | Dept {student['department']} allowed | "
            f"CGPA {student['cgpa']:.2f} >= {drive['min_cgpa']:.2f} | Backlogs {student['active_backlogs']} <= {drive['max_backlogs']}"
        )
    return False, "NOT ELIGIBLE: " + "; ".join(reasons)


def generate_drive_shortlist(drive, db_path=None):
    """Evaluate all students for a placement drive and separate eligible shortlist from excluded explanations."""
    conn = get_connection(db_path)
    try:
        students = [dict(r) for r in conn.execute("SELECT * FROM students ORDER BY cgpa DESC, roll_no ASC").fetchall()]
    finally:
        conn.close()

    attendance_map = list_drive_attendance(drive["id"], db_path=db_path)
    eligible = []
    excluded = []

    for s in students:
        ok, explanation = evaluate_student_for_drive(s, drive)
        entry = {
            **s,
            "eligible": ok,
            "explanation": explanation,
            "attendance_status": attendance_map.get(s["id"], "NOT_MARKED"),
        }
        if ok:
            eligible.append(entry)
        else:
            excluded.append(entry)

    return {"eligible": eligible, "excluded": excluded}


def export_shortlist_csv(drive, db_path=None):
    """Export only verified eligible candidates for recruiter handoff."""
    results = generate_drive_shortlist(drive, db_path=db_path)
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["roll_no", "student_name", "department", "cgpa", "active_backlogs", "skills", "verification_status", "attendance_status"])
    for s in results["eligible"]:
        writer.writerow([
            s["roll_no"],
            s["student_name"],
            s["department"],
            f"{s['cgpa']:.2f}",
            s["active_backlogs"],
            s["skills"],
            s["verification_status"],
            s["attendance_status"],
        ])
    return buf.getvalue()
