import io
import os
import pytest
from app import create_app


@pytest.fixture
def client(tmp_path):
    db_file = os.path.join(str(tmp_path), "web_foundry.db")
    up_dir = os.path.join(str(tmp_path), "uploads")
    application = create_app(db_path=db_file, upload_dir=up_dir)
    application.config["TESTING"] = True
    with application.test_client() as test_client:
        yield test_client


def test_http_batch_claim_upload_validation_and_report_route(client):
    res_batch = client.post(
        "/",
        data={
            "action": "add_batch",
            "heat_number": "HT-99",
            "pump_model": "AgriFlow 5HP",
            "pattern_code": "PAT-OUT-A1",
            "pouring_date": "2026-02-01",
        },
    )
    assert res_batch.status_code == 200

    # Bad extension uploaded through HTTP -> 400
    bad_upload = client.post(
        "/",
        data={
            "action": "add_claim",
            "claim_code": "CLM-BAD",
            "batch_id": "1",
            "defect_zone": "Outlet Flange",
            "months_in_field": "9.0",
            "claim_cost_inr": "12000",
            "claim_image": (io.BytesIO(b"<script>alert(1)</script>"), "payload.html"),
        },
        content_type="multipart/form-data",
    )
    assert bad_upload.status_code == 400
    assert b"Unsupported image format" in bad_upload.data

    # Valid JPEG magic bytes -> 200
    good_upload = client.post(
        "/",
        data={
            "action": "add_claim",
            "claim_code": "CLM-GOOD",
            "batch_id": "1",
            "defect_zone": "Outlet Flange",
            "months_in_field": "9.0",
            "claim_cost_inr": "12000",
            "claim_image": (io.BytesIO(b"\xff\xd8\xff\xe0" + b"0" * 32), "crack.jpg"),
        },
        content_type="multipart/form-data",
    )
    assert good_upload.status_code == 200
    assert b"CLM-GOOD" in good_upload.data

    rep = client.get("/reports")
    assert rep.status_code == 200
    assert b"PAT-OUT-A1" in rep.data
