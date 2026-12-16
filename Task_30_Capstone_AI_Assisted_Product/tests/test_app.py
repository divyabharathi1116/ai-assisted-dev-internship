import os
import pytest
from app import create_app


@pytest.fixture
def client(tmp_path):
    db_file = os.path.join(str(tmp_path), "test_career.db")
    app = create_app(db_path=db_file)
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client


def test_home_and_resources_pages_load(client):
    home = client.get("/")
    assert home.status_code == 200
    assert b"Explore Your Career Roadmap After Class 12" in home.data

    resources = client.get("/resources")
    assert resources.status_code == 200
    assert b"NPTEL / SWAYAM" in resources.data


def test_advisor_get_and_valid_post_saves_roadmap(client):
    get_res = client.get("/advisor")
    assert get_res.status_code == 200

    post_res = client.post(
        "/advisor",
        data={
            "student_name": "Kavya Menon",
            "stream": "Commerce",
            "interest": "Business & Finance",
            "budget": "Medium (State / Aided)",
            "percentage": "82.4",
        },
        follow_redirects=True,
    )
    assert post_res.status_code == 200
    assert b"Accounting, Finance" in post_res.data
    assert b"Kavya Menon" in post_res.data

    home_after = client.get("/")
    assert b"Kavya Menon" in home_after.data


def test_advisor_invalid_input_returns_400_with_errors(client):
    res = client.post(
        "/advisor",
        data={
            "student_name": "",
            "stream": "Science (PCM)",
            "interest": "Software & Technology",
            "budget": "Low (Free / Govt Colleges)",
            "percentage": "150",
        },
    )
    assert res.status_code == 400
    assert b"Student name is required." in res.data
    assert b"Percentage must be between 0 and 100." in res.data


def test_missing_roadmap_returns_404(client):
    res = client.get("/roadmap/9999")
    assert res.status_code == 404
    assert b"Roadmap Not Found" in res.data
