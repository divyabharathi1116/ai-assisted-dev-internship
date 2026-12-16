import os
import pytest
from app import create_app


@pytest.fixture
def client(tmp_path):
    db_file = os.path.join(str(tmp_path), "web_placement.db")
    application = create_app(db_path=db_file)
    application.config["TESTING"] = True
    with application.test_client() as test_client:
        yield test_client


def test_http_role_boundary_and_drive_shortlist_workflow(client):
    client.post(
        "/",
        data={
            "action": "add_student",
            "roll_no": "23CS901",
            "student_name": "Divya K",
            "department": "CSE",
            "cgpa": "8.6",
            "active_backlogs": "0",
            "skills": "Python",
        },
    )

    # Attempt verification as STUDENT role -> HTTP 403
    forbidden = client.post(
        "/student/1",
        data={
            "mode": "staff_verify",
            "actor_role": "STUDENT",
            "staff_name": "Divya",
            "cgpa": "9.9",
            "active_backlogs": "0",
            "verification_status": "VERIFIED",
        },
    )
    assert forbidden.status_code == 403
    assert b"Only Placement Staff" in forbidden.data

    # Staff verifies student -> HTTP 200
    ok = client.post(
        "/student/1",
        data={
            "mode": "staff_verify",
            "actor_role": "STAFF",
            "staff_name": "Placement Officer",
            "cgpa": "8.6",
            "active_backlogs": "0",
            "verification_status": "VERIFIED",
        },
    )
    assert ok.status_code == 200
    assert b"VERIFIED" in ok.data

    # Create drive & check shortlist export
    client.post(
        "/drives",
        data={
            "company_name": "Acme Cloud",
            "role_title": "Analyst",
            "min_cgpa": "8.0",
            "max_backlogs": "0",
            "allowed_departments": "CSE",
            "drive_date": "2027-02-01",
        },
    )
    csv_res = client.get("/drives/1/export.csv")
    assert csv_res.status_code == 200
    assert b"23CS901,Divya K" in csv_res.data
