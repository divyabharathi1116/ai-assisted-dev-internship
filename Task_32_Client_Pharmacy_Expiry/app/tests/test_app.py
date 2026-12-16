import os
import pytest
from app import create_app


@pytest.fixture
def client(tmp_path):
    db_file = os.path.join(str(tmp_path), "web_pharmacy.db")
    application = create_app(db_path=db_file)
    application.config["TESTING"] = True
    with application.test_client() as test_client:
        yield test_client


def test_routes_load_and_import_flow_works(client):
    assert client.get("/").status_code == 200
    assert client.get("/import").status_code == 200
    assert client.get("/transfers").status_code == 200
    assert client.get("/reports").status_code == 200

    res = client.post(
        "/import",
        data={
            "csv_text": (
                "store_code,medicine_name,batch_number,expiry_date,quantity,unit_cost_inr,cold_chain_required\n"
                "ST-01,TestMed,TM-1,2026-12-30,10,50,0"
            )
        },
    )
    assert res.status_code == 200
    assert b"Inserted:" in res.data
    assert b"TestMed" in client.get("/").data
