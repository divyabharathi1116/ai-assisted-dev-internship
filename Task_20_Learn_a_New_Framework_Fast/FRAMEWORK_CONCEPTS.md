# FastAPI Framework Concepts

## 1. What Is an API?
An **Application Programming Interface (API)** is a structured way for two programs to communicate. In web development, a client (browser, mobile app, or Python script) sends HTTP requests (`GET`, `POST`, `PUT`, `DELETE`) to URLs and receives structured JSON responses.

## 2. What Is FastAPI, and Why Select It for Beginners?
**FastAPI** (`fastapi.tiangolo.com`) is a modern Python web framework for building APIs based on standard Python type hints. It is great for beginners because:
- Routes look like normal Python functions decorated with `@app.get(...)` or `@app.post(...)`.
- Request validation happens automatically via **Pydantic** (`BaseModel`).
- Interactive API documentation (`/docs` Swagger UI and `/redoc`) is generated automatically with zero extra code.

## 3. Core Building Blocks Used in This Project
- **Endpoint (Path Operation):** A URL path paired with an HTTP method (e.g., `@app.get("/resources/{resource_id}")`).
- **HTTP Methods:**
  - `GET`: Read data (`200 OK`)
  - `POST`: Create a new resource (`201 Created`)
  - `PUT`: Update an existing resource (`200 OK`)
  - `DELETE`: Delete a resource (`200 OK` with confirmation message, or `204 No Content`)
- **Pydantic (`BaseModel` & `Field`):** Validates JSON request bodies automatically and returns `422 Unprocessable Entity` when required fields are missing or invalid.
- **`HTTPException` & `status`:** Raises clean HTTP errors (such as `404 Not Found` or `409 Conflict`) with a JSON `{"detail": "..."}` body.
- **Automatic Docs (`/docs`):** FastAPI inspects your type hints and Pydantic models to generate an interactive Swagger UI page where you can test every endpoint in a browser.
