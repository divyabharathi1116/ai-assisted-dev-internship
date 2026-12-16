# Test Results – Student Resource API (FastAPI)

**Environment:** Python 3.15.2, FastAPI 0.168.1, Pydantic 2.14.4, Uvicorn 0.57.0, httpx 0.29.0 (isolated `venv`)  
**Command executed:** `py -B -m unittest test_main.py -v`  
**Observed Result:** `Ran 7 tests in 0.592s — OK`

| # | Test Method | Endpoints & Cases Verified | Expected Status | Actual Result |
|---|---|---|---|---|
| 1 | `test_1_root_endpoint` | `GET /` root overview & count | `200 OK` | Passed (`ok`) |
| 2 | `test_2_get_all_resources` | `GET /resources` returns 2 fictional resources | `200 OK` | Passed (`ok`) |
| 3 | `test_3_get_single_resource_and_missing_id` | `GET /resources/1`, `/resources/999` (`404`), `/resources/abc` (`422`) | `200`, `404`, `422` | Passed (`ok`) |
| 4 | `test_4_create_resource_and_reject_invalid_or_duplicate` | `POST /resources` valid (`201`), duplicate title (`409`), blank title `"   "` (`422`) | `201`, `409`, `422` | Passed (`ok`) |
| 5 | `test_5_update_resource` | `PUT /resources/1` (`200`), `PUT /resources/999` (`404`) | `200`, `404` | Passed (`ok`) |
| 6 | `test_6_delete_resource` | `DELETE /resources/2` (`200`), confirm `GET /resources/2` (`404`), second delete (`404`) | `200`, `404`, `404` | Passed (`ok`) |
| 7 | `test_7_interactive_docs_available` | `GET /docs` (Swagger UI) and `GET /openapi.json` | `200`, `200` | Passed (`ok`) |
