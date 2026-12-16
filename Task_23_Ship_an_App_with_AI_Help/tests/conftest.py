"""Shared pytest fixtures for the Student Study Planner tests."""

import re
import secrets
import pytest

from app import create_app


@pytest.fixture()
def app(tmp_path):
    db_file = tmp_path / "test_study_planner.db"
    flask_app = create_app(
        {
            "TESTING": True,
            "SECRET_KEY": secrets.token_hex(32),
            "DB_PATH": db_file,
        }
    )
    return flask_app


@pytest.fixture()
def client(app):
    return app.test_client()


def extract_csrf(response_data):
    """Extract CSRF token from rendered HTML form."""
    html = response_data.decode("utf-8")
    match = re.search(r'name="csrf_token"\s+value="([^"]+)"', html)
    assert match is not None, "Expected CSRF token hidden input in HTML"
    return match.group(1)
