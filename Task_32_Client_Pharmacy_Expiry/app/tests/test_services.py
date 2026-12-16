import os
from datetime import date
import pytest
from csv_import import import_batches_from_csv
from database import init_db
from expiry_service import (
    build_mock_whatsapp_preview,
    get_expiry_dashboard_items,
    record_simulated_fridge_reading,
)
from report_service import generate_weekly_report
from transfer_service import transfer_batch_stock


def test_expiry_buckets_whatsapp_fridge_transfer_and_weekly_report(tmp_path):
    db_file = os.path.join(str(tmp_path), "pharmacy_svc.db")
    init_db(db_file)

    import_batches_from_csv(
        "\n".join(
            [
                "store_code,medicine_name,batch_number,expiry_date,quantity,unit_cost_inr,cold_chain_required",
                "ST-01,InsulinVax,V-1,2026-12-25,10,500.00,1",
                "ST-02,PainGel,P-2,2026-12-01,5,100.00,0",
            ]
        ),
        db_path=db_file,
    )

    ref = date(2026, 12, 16)
    items = get_expiry_dashboard_items(db_path=db_file, reference_date=ref)
    assert items[0]["status"] == "EXPIRED"
    assert items[1]["status"] == "CRITICAL_30"

    preview = build_mock_whatsapp_preview(items)
    assert "SIMULATED WHATSAPP EXPIRY ALERT" in preview
    assert "InsulinVax" in preview

    ok_reading = record_simulated_fridge_reading("ST-01", 4.5, db_path=db_file)
    alert_reading = record_simulated_fridge_reading("ST-01", 9.8, db_path=db_file)
    assert ok_reading["status"] == "NORMAL_2_TO_8C"
    assert alert_reading["status"] == "OUT_OF_RANGE_ALERT"

    insulin_id = items[1]["id"]
    transfer_res = transfer_batch_stock(insulin_id, "ST-03", 4, "Higher demand at East branch", db_path=db_file)
    assert transfer_res["transferred_qty"] == 4
    assert transfer_res["remaining_source_qty"] == 6

    report = generate_weekly_report(db_path=db_file, reference_date=ref)
    assert report["cold_chain_alerts"] == 1
    assert report["transfer_count"] == 1
    assert report["transferred_units"] == 4
    assert report["expired_value_inr"] == 500.0
