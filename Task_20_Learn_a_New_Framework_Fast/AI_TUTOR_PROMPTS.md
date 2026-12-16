# AI Tutor Prompts Used – Learning FastAPI

## Stage 1 – Understanding FastAPI Basics
> "Explain what an API, FastAPI, an endpoint, HTTP methods (GET/POST/PUT/DELETE), Pydantic BaseModel, and automatic `/docs` documentation are in simple beginner-friendly English."

## Stage 2 – Compatibility & Project Setup
> "Check whether Python 3.15.2 works with FastAPI, Uvicorn, Pydantic, and httpx on Windows, and explain how to set up a virtual environment in PowerShell without changing the global Python installation."

## Stage 3 – Building the Student Resource API
> "Help me design a Student Resource API in FastAPI using an in-memory dictionary, Pydantic models in `models.py` (`ResourceCreate`, `ResourceUpdate`, `Resource`), proper HTTP status codes (`200`, `201`, `404`, `409`, `422`), and `HTTPException` errors."

## Stage 4 – Testing & Verification
> "Show me how to write `unittest` tests using `fastapi.testclient.TestClient` to verify all CRUD endpoints, invalid inputs, missing IDs, and `/docs` availability."
