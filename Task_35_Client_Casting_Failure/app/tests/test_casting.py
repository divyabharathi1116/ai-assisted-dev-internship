import os
import pytest
from claim_service import (
    create_casting_batch,
    create_warranty_claim,
    list_claims,
    validate_and_save_claim_image,
)
from database import init_db
from report_service import generate_weekly_failure_report


def test_image_upload_strict_validation(tmp_path):
    upload_dir = os.path.join(str(tmp_path), "uploads")

    # Reject bad extension
    with pytest.raises(ValueError, match="Unsupported image format"):
        validate_and_save_claim_image("malware.exe", b"MZ...", upload_dir)

    # Reject spoofed PNG header
    with pytest.raises(ValueError, match="PNG header signature"):
        validate_and_save_claim_image("fake.png", b"NOT_A_PNG", upload_dir)

    # Reject > 2 MB payload
    oversized = b"\x89PNG\r\n\x1a\n" + (b"0" * (2 * 1024 * 1024 + 10))
    with pytest.raises(ValueError, match="at most 2 MB"):
        validate_and_save_claim_image("big.png", oversized, upload_dir)

    # Accept genuine PNG header under size limit & randomize filename
    valid_png = b"\x89PNG\r\n\x1a\n" + b"0" * 64
    saved_name = validate_and_save_claim_image("../../crack_photo.png", valid_png, upload_dir)
    assert saved_name.endswith(".png")
    assert ".." not in saved_name
    assert os.path.exists(os.path.join(upload_dir, saved_name))


def test_batch_claim_filtering_and_weekly_outlet_report(tmp_path):
    db_file = os.path.join(str(tmp_path), "foundry.db")
    init_db(db_file)

    bid = create_casting_batch(
        {
            "heat_number": "HT-2026-11",
            "pump_model": "AgriFlow 5HP",
            "pattern_code": "PAT-OUT-A1",
            "pouring_date": "2026-01-18",
        },
        db_path=db_file,
    )

    create_warranty_claim(
        {
            "claim_code": "CLM-1",
            "batch_id": bid,
            "defect_zone": "Outlet Flange",
            "months_in_field": "8.5",
            "claim_cost_inr": "12500",
        },
        db_path=db_file,
    )
    create_warranty_claim(
        {
            "claim_code": "CLM-2",
            "batch_id": bid,
            "defect_zone": "Mounting Foot",
            "months_in_field": "4.0",
            "claim_cost_inr": "8000",
        },
        db_path=db_file,
    )

    outlet_only = list_claims(defect_zone="Outlet Flange", db_path=db_file)
    assert len(outlet_only) == 1
    assert outlet_only[0]["claim_code"] == "CLM-1"

    report = generate_weekly_failure_report(db_path=db_file)
    assert report["total_claims"] == 2
    assert report["total_cost_inr"] == 20500.0
    assert report["outlet_flange_claims"] == 1
    assert report["outlet_8_10_month_cluster"] == 1
    assert report["pattern_breakdown"][0]["pattern_code"] == "PAT-OUT-A1"
