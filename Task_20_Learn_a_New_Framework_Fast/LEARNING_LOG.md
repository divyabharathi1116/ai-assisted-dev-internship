# FastAPI Learning Log (Stages 1 to 4)

## Stage 1 – Understanding
Studied core API and FastAPI concepts before writing code:
- **API & Endpoints:** URL routes mapped to HTTP methods (`GET`, `POST`, `PUT`, `DELETE`).
- **FastAPI:** Python type-hint web framework that validates requests and builds OpenAPI/Swagger `/docs` automatically.
- **Pydantic:** `BaseModel` schemas (`ResourceCreate`, `ResourceUpdate`, `Resource`) that validate incoming JSON payloads.
- **Environment Compatibility Check:** Verified **Python 3.15.2** works natively with prebuilt wheels for `fastapi-0.168.1`, `uvicorn-0.57.0`, `pydantic-2.14.4`, `pydantic-core-2.50.5` (`cp315-win_amd64`), and `httpx-0.29.0` inside an isolated virtual environment without altering global Python.

## Stage 2 – Building
1. Created `models.py` with `Field(min_length=1, ...)` and a custom `@field_validator` rejecting whitespace-only strings.
2. Built `main.py` with:
   - `GET /` (root overview)
   - `GET /resources` (list all resources)
   - `GET /resources/{resource_id}` (fetch one or `404`)
   - `POST /resources` (create with `201 Created`, or `409 Conflict` on duplicate title)
   - `PUT /resources/{resource_id}` (update or `404` / `409`)
   - `DELETE /resources/{resource_id}` (delete or `404`)

## Stage 3 – Testing
- Ran `TestClient` suite (`test_main.py`) in an isolated virtual environment (`Python 3.15.2`, `FastAPI 0.168.1`):
  - `Ran 7 tests in 0.592s — OK`
  - Verified live Uvicorn server startup (`uvicorn main:app`) and HTTP `200` on `/` and `/docs`.
  - Observed `StarletteDeprecationWarning` noting `starlette 1.10.0` suggests `httpx2` as a newer alternative to `httpx`, though all 7 `TestClient` tests passed cleanly.

## Stage 4 – Learning Review
| Topic | What I Asked AI | What AI Explained | Official Docs Check | Result |
|---|---|---|---|---|
| Blank strings in Pydantic | Does `str` reject `"   "`? | Initially implied `str` catches missing text | Pydantic & FastAPI docs show `str` accepts `"   "` unless constrained | **Corrected:** Added `Field(min_length=1)` + `@field_validator` |
| `TestClient` dependency | What is needed to run `TestClient`? | Some snippets omit `httpx` | FastAPI Testing docs confirm `httpx` is required | **Corrected:** Added `httpx>=0.27.0` to `requirements.txt` |
| Swagger error docs | How does `/docs` show `404`? | `response_model` covers `2xx` only | FastAPI docs confirm `responses={404: ...}` documents error schemas | **Verified** in `fastapi.tiangolo.com` |
| Windows `venv` activation | How to activate `.venv` in PowerShell? | `source .venv/bin/activate` (Linux) | Python 3 `venv` docs show `.\.venv\Scripts\Activate.ps1` | **Corrected** for Windows PowerShell |
