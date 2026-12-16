import os
import pytest
from database import init_db
from drive_service import create_drive, get_drive, record_drive_attendance
from shortlist_service import export_shortlist_csv, generate_drive_shortlist
from student_service import create_or_import_student, list_students, update_student_self_profile
from verification_service import staff_verify_student


def test_role_boundary_student_cannot_self_verify_only_staff_can(tmp_path):
    db_file = os.path.join(str(tmp_path), "placement.db")
    init_db(db_file)

    sid = create_or_import_student(
        {
            "roll_no": "23CS101",
            "student_name": "Nikhil Raj",
            "department": "CSE",
            "cgpa": "8.45",
            "active_backlogs": "0",
            "skills": "Python",
            "verification_status": "VERIFIED",  # Must be ignored by service
        },
        db_path=db_file,
    )
    student = list_students(db_path=db_file)[0]
    assert student["verification_status"] == "PENDING"

    update_student_self_profile(sid, "Python, Flask, SQL", "https://example.edu/cv", db_path=db_file)
    with pytest.raises(PermissionError):
        staff_verify_student(sid, "Nikhil", role="STUDENT", status="VERIFIED", db_path=db_file)

    staff_verify_student(sid, "Prof. Krishnan", role="STAFF", cgpa=8.5, active_backlogs=0, status="VERIFIED", db_path=db_file)
    verified = list_students(verified_only=True, db_path=db_file)
    assert len(verified) == 1
    assert verified[0]["verified_by"] == "Prof. Krishnan"


def test_explainable_shortlisting_attendance_and_csv_export(tmp_path):
    db_file = os.path.join(str(tmp_path), "shortlist.db")
    init_db(db_file)

    s1 = create_or_import_student(
        {"roll_no": "23CS101", "student_name": "Asha", "department": "CSE", "cgpa": "8.5", "active_backlogs": "0"},
        db_path=db_file,
    )
    s2 = create_or_import_student(
        {"roll_no": "23CS102", "student_name": "Bala", "department": "CSE", "cgpa": "6.8", "active_backlogs": "0"},
        db_path=db_file,
    )
    s3 = create_or_import_student(
        {"roll_no": "23IT103", "student_name": "Charu", "department": "IT", "cgpa": "8.9", "active_backlogs": "0"},
        db_path=db_file,
    )
    staff_verify_student(s1, "Staff A", role="STAFF", status="VERIFIED", db_path=db_file)
    staff_verify_student(s2, "Staff A", role="STAFF", status="VERIFIED", db_path=db_file)
    # s3 intentionally left PENDING

    drive_id = create_drive(
        {
            "company_name": "TechNova",
            "role_title": "SDE Intern",
            "min_cgpa": "7.5",
            "max_backlogs": "0",
            "allowed_departments": "CSE,IT",
            "drive_date": "2027-01-15",
        },
        db_path=db_file,
    )
    drive = get_drive(drive_id, db_path=db_file)
    shortlist = generate_drive_shortlist(drive, db_path=db_file)

    assert len(shortlist["eligible"]) == 1
    assert shortlist["eligible"][0]["roll_no"] == "23CS101"
    assert "ELIGIBLE:" in shortlist["eligible"][0]["explanation"]

    excluded_map = {s["roll_no"]: s["explanation"] for s in shortlist["excluded"]}
    assert "CGPA 6.80 < minimum 7.50" in excluded_map["23CS102"]
    assert "PENDING" in excluded_map["23IT103"]

    record_drive_attendance(drive_id, s1, "ATTENDED", db_path=db_file)
    csv_out = export_shortlist_csv(drive, db_path=db_file)
    assert "23CS101,Asha,CSE,8.50,0" in csv_out
    assert ",ATTENDED" in csv_out
