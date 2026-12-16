This project demonstrates my learning of FastAPI by building and testing a Student Resource API with AI tutoring.

# Student Resource API (FastAPI)

## What FastAPI Is & Why I Selected It
**FastAPI** (`https://fastapi.tiangolo.com/`) is a modern Python web framework for building REST APIs using standard Python type hints and **Pydantic**. I selected it for a beginner API project because it requires very little boilerplate, validates JSON inputs automatically, and generates interactive Swagger UI documentation at `/docs` out of the box.

## Features
- Root overview endpoint (`GET /`)
- List all student resources (`GET /resources`)
- Get a single resource by ID (`GET /resources/{resource_id}`)
- Add a new resource with duplicate-title protection (`POST /resources`)
- Update an existing resource (`PUT /resources/{resource_id}`)
- Delete a resource (`DELETE /resources/{resource_id}`)
- Pydantic validation (`models.py`) rejecting empty or whitespace-only fields (`422 Unprocessable Entity`)
- Helpful HTTP status codes (`200`, `201`, `404`, `409`, `422`) and interactive `/docs`

## Technology Stack
- **Python 3.15.2** (compatible prebuilt wheels verified for `fastapi-0.168.1`, `pydantic-2.14.4`, `pydantic-core-2.50.5`, `uvicorn-0.57.0`, `httpx-0.29.0`)
- **FastAPI** + **Pydantic** + **Uvicorn**
- **unittest** + **`fastapi.testclient.TestClient`**

## Project Structure
```text
Task_20_Learn_a_New_Framework_Fast/
├── main.py
├── models.py
├── requirements.txt
├── test_main.py
├── LEARNING_LOG.md
├── AI_TUTOR_PROMPTS.md
├── OFFICIAL_DOCUMENTATION_CHECK.md
├── FRAMEWORK_CONCEPTS.md
├── TEST_RESULTS.md
├── WHAT_I_LEARNED.md
└── README.md
```

## Installation Instructions (Windows PowerShell)
Run these commands inside `Task_20_Learn_a_New_Framework_Fast` (use `py` on Windows if `python` points to the Microsoft Store alias):

1. Create a virtual environment:
   ```powershell
   cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_20_Learn_a_New_Framework_Fast
   py -m venv .venv
   ```
2. Activate the virtual environment:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
   *(If PowerShell blocks script activation, run: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`.)*
3. Install dependencies:
   ```powershell
   py -m pip install -r requirements.txt
   ```

## Run Commands
Start the FastAPI server:
```powershell
py -m uvicorn main:app --reload
```
Open interactive Swagger UI documentation in your browser:
`http://127.0.0.1:8000/docs`

## API Endpoint List
- `GET /` — API welcome message, `/docs` link, and resource count
- `GET /resources` — List all fictional resources
- `GET /resources/{resource_id}` — Fetch resource by ID (`404` if missing)
- `POST /resources` — Create resource (`201 Created`, `409 Conflict` if title exists, `422` on invalid input)
- `PUT /resources/{resource_id}` — Update resource (`200 OK`, `404` if missing)
- `DELETE /resources/{resource_id}` — Delete resource (`200 OK`, `404` if missing)

## How to Test the API
With your virtual environment activated:
```powershell
py -m unittest test_main.py -v
```
**Observed Test Result:** `Ran 7 tests in 0.592s — OK`

## Official Documentation Links
- **FastAPI:** https://fastapi.tiangolo.com/
- **Python 3:** https://docs.python.org/3/

## Screenshot Instructions
1. Start the server with `py -m uvicorn main:app --reload`.
2. Open `http://127.0.0.1:8000/docs` in your browser, expand an endpoint (e.g., `GET /resources` or `POST /resources`), click **Try it out → Execute**, and capture the browser window with `Win + Shift + S`.
3. Capture your terminal running `py -m unittest test_main.py -v` showing all 7 tests passing.

## What AI Taught Well vs. Verified / Corrected with Official Docs
- **Taught well:** FastAPI route decorators, `HTTPException`, `status` constants, and `TestClient` structure.
- **Verified & corrected:** Added explicit `@field_validator` checks for whitespace-only strings (`"   "`), added `httpx>=0.27.0` to `requirements.txt` for `TestClient`, and used Windows PowerShell `.\.venv\Scripts\Activate.ps1` instead of Linux `source` commands.

## What I Learned
- FastAPI + Pydantic turns standard Python type hints into automatic validation and live `/docs` documentation.

## What I Would Do Differently Next Time
- Persist resources in SQLite instead of an in-memory dictionary and add `responses={404: ...}` schema models for Swagger error documentation.

## Honest AI Usage Disclosure
- Used an AI tutor to learn FastAPI concepts and scaffold the API, then checked key behaviors against `fastapi.tiangolo.com` and `docs.python.org/3` and verified all 7 CRUD/validation/docs tests inside an isolated Python 3.15.2 virtual environment.
