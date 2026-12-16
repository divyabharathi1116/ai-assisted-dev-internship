# Official Documentation Check – FastAPI & Python 3

All framework details in this project were checked against official documentation:
- **FastAPI Official Documentation:** https://fastapi.tiangolo.com/
- **Python 3 Official Documentation:** https://docs.python.org/3/

## Verification Log

| Concept / AI Claim | Checked Against | Result (Correct / Incomplete / Corrected) |
|---|---|---|
| **FastAPI CLI & Server (`fastapi dev main.py` vs `uvicorn main:app --reload`)** | FastAPI First Steps docs | **Verified & Clarified:** FastAPI docs show `fastapi dev main.py`; `uvicorn main:app --reload` also works directly when `uvicorn` is installed in `requirements.txt`. |
| **Path & Query Type Validation (`422`)** | FastAPI Path Parameters docs | **Verified:** Declaring `resource_id: int` causes FastAPI to parse `int` and return `422` automatically for non-integer paths like `/resources/abc`. |
| **Pydantic `BaseModel` Request Body** | FastAPI Request Body docs | **Verified & Improved:** FastAPI validates types automatically, but Pydantic `str` still accepts `"   "` unless you add `Field(min_length=1)` and a whitespace-stripping `@field_validator`. |
| **HTTP Status Codes (`status.HTTP_201_CREATED`)** | FastAPI Response Status Code docs | **Verified:** Setting `status_code=status.HTTP_201_CREATED` on `@app.post(...)` overrides the default `200` status cleanly. |
| **`HTTPException` & Swagger UI Error Docs** | FastAPI Handling Errors docs | **Verified & Noted:** Raising `HTTPException(status_code=404, detail=...)` returns a JSON error; `response_model` applies to `2xx` responses, whereas documenting non-`2xx` schemas in `/docs` uses `responses={404: ...}`. |
| **Testing with `TestClient` (`httpx` required)** | FastAPI Testing docs | **Verified & Corrected:** AI examples sometimes omit `httpx` from `requirements.txt`, which causes `TestClient(app)` to fail with `RuntimeError`. Added `httpx>=0.27.0` explicitly to `requirements.txt`. |
| **Windows PowerShell `venv` Activation** | Python 3 `venv` official docs | **Verified:** In PowerShell, activate with `.\.venv\Scripts\Activate.ps1` (if script execution is blocked, run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`). |
