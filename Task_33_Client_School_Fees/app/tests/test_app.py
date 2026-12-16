import os
import pytest
from app import create_app


@pytest.fixture
def client(tmp_path):
    db_file = os.path.join(str(tmp_path), "web_school.db")
    application = create_app(db_path=db_file)
    application.config["TESTING"] = True
    with application.test_client() as test_client:
        yield test_client


def test_import_detail_simulated_payment_and_csv_export_routes(client):
    client.post(
        "/import",
        data={
            "csv_text": (
                "admission_no,student_name,class_section,guardian_contact_masked,term_label,amount_due_inr,due_date,status\n"
                "ADM-501,Meera Rao,Class 7,9998887776,Term 2,3800,2026-12-18,UNPAID"
            )
        },
    )
    home = client.get("/")
    assert home.status_code == 200
    assert b"Meera Rao" in home.data

    detail = client.get("/account/1")
    assert detail.status_code == 200
    assert b"upi://pay?" in detail.data

    paid = client.post("/account/1/pay", data={"payment_mode": "SIMULATED_UPI"}, follow_redirects=True)
    assert paid.status_code == 200
    assert b"RCPT-ADM-501" in paid.data

    export_res = client.get("/export.csv")
    assert export_res.status_code == 200
    assert b"ADM-501,Meera Rao" in export_res.data
