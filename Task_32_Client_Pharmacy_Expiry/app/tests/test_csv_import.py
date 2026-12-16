import os
from database import get_connection, init_db
from csv_import import import_batches_from_csv


def test_csv_import_valid_duplicate_invalid_date_and_missing_fields(tmp_path):
    db_file = os.path.join(str(tmp_path), "pharmacy.db")
    init_db(db_file)

    csv_payload = "\n".join(
        [
            "store_code,medicine_name,batch_number,expiry_date,quantity,unit_cost_inr,cold_chain_required",
            "ST-01,AmoxyPlus,B-101,2026-12-28,20,30.00,0",
            "ST-01,AmoxyPlus,B-101,2026-12-28,20,30.00,0",  # duplicate in same file
            "ST-02,InsulinPen,I-202,28-12-2026,10,400.00,1",  # invalid date format
            "ST-03,CoughSyrup,,2027-01-15,15,90.00,0",  # missing batch_number
            "ST-99,UnknownStore,U-1,2027-01-15,5,50.00,0",  # unknown store
        ]
    )

    res = import_batches_from_csv(csv_payload, db_path=db_file)
    assert res["inserted"] == 1
    assert res["duplicates_skipped"] == 1
    assert len(res["errors"]) == 3

    # Re-importing the valid row skips as DB duplicate
    res_again = import_batches_from_csv(
        "store_code,medicine_name,batch_number,expiry_date,quantity,unit_cost_inr\n"
        "ST-01,AmoxyPlus,B-101,2026-12-28,20,30.00",
        db_path=db_file,
    )
    assert res_again["inserted"] == 0
    assert res_again["duplicates_skipped"] == 1
