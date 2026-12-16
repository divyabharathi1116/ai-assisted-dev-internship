"""API endpoint and regression tests for Task 29 Student Registration API."""

from unittest.mock import patch

from app import create_app


def test_health_and_students_endpoints():
    app = create_app(log_file=False)
    client = app.test_client()
    assert client.get("/health").status_code == 200
    assert client.get("/students").get_json() == {"students": [], "count": 0}


def test_valid_registration_and_case_insensitive_duplicate():
    app = create_app(log_file=False)
    client = app.test_client()

    res1 = client.post("/register", json={"name": "Aarav", "email": "aarav@example.edu"})
    assert res1.status_code == 201

    res_dup = client.post("/register", json={"name": "Aarav", "email": "Aarav@Example.EDU"})
    assert res_dup.status_code == 409


def test_missing_or_null_fields_and_bad_json_return_400_not_500():
    app = create_app(log_file=False)
    client = app.test_client()

    assert client.post("/register", json={"name": "Meera", "email": None}).status_code == 400
    assert client.post("/register", json={"name": "Meera"}).status_code == 400
    assert client.post("/register", data="not-json").status_code == 400


def test_unexpected_internal_error_returns_safe_500():
    app = create_app(log_file=False)
    client = app.test_client()

    with patch.object(app.config["SERVICE"], "register_student", side_effect=RuntimeError("DB timeout")):
        res = client.post("/register", json={"name": "Aarav", "email": "aarav@example.edu"})
    assert res.status_code == 500
    assert "DB timeout" not in res.get_json()["error"]
