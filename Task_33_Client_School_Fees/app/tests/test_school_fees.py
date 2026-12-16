import os
from database import init_db
from fee_service import (
    export_fee_ledger_csv,
    get_fee_summary,
    import_fee_accounts_csv,
    list_fee_accounts,
)
from notification_service import generate_parent_notices
from receipt_service import generate_mock_upi_link, record_simulated_payment


def test_import_validation_masking_upi_receipt_notices_and_export(tmp_path):
    db_file = os.path.join(str(tmp_path), "school.db")
    init_db(db_file)

    csv_data = "\n".join(
        [
            "admission_no,student_name,class_section,guardian_contact_masked,term_label,amount_due_inr,due_date,status",
            "ADM-101,Aarav,Class 6,9876543210,Term 2,4500.00,2026-12-10,OVERDUE",
            "ADM-101,Aarav Dup,Class 6,9876543210,Term 2,4500.00,2026-12-10,OVERDUE",
            "ADM-102,Bad Amount,Class 6,9876543211,Term 2,-50,2026-12-10,UNPAID",
            "ADM-103,,Class 6,9876543211,Term 2,4000,2026-12-10,UNPAID",
        ]
    )

    res = import_fee_accounts_csv(csv_data, db_path=db_file)
    assert res["inserted"] == 1
    assert res["duplicates_skipped"] == 1
    assert len(res["errors"]) == 2

    accounts = list_fee_accounts(db_path=db_file)
    assert len(accounts) == 1
    acc = accounts[0]
    assert acc["guardian_contact_masked"] == "XXXXXX3210"

    upi = generate_mock_upi_link(acc)
    assert upi.startswith("upi://pay?")
    assert "4500.00" in upi

    notices = generate_parent_notices(acc)
    assert "Pay at school office" in notices["sms_text"]
    assert "PRINT / OFFICE COPY" in notices["printable_slip"]

    receipt = record_simulated_payment(acc["id"], db_path=db_file)
    assert receipt["receipt_no"].startswith("RCPT-ADM-101")

    summary = get_fee_summary(db_path=db_file)
    assert summary["paid_count"] == 1
    assert summary["pending_amount_inr"] == 0.0

    exported = export_fee_ledger_csv(db_path=db_file)
    assert "ADM-101,Aarav,Class 6,XXXXXX3210" in exported
    assert ",PAID" in exported
