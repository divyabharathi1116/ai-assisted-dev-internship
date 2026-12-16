"""Unit and regression tests for StudentService."""

import pytest

from student_service import DuplicateStudentError, StudentService


def test_register_valid_student_normalizes_email():
    svc = StudentService()
    rec = svc.register_student({"name": "  Aarav  ", "email": "  Aarav@Example.EDU  "})
    assert rec == {"id": 1, "name": "Aarav", "email": "aarav@example.edu"}


def test_duplicate_case_insensitive_rejected():
    svc = StudentService()
    svc.register_student({"name": "Aarav", "email": "aarav@example.edu"})
    with pytest.raises(DuplicateStudentError):
        svc.register_student({"name": "Aarav", "email": "AARAV@EXAMPLE.EDU"})


@pytest.mark.parametrize(
    "bad_payload",
    [
        None,
        "raw-string",
        {},
        {"name": "Meera"},
        {"name": "Meera", "email": None},
        {"name": "   ", "email": "meera@example.edu"},
        {"name": "Meera", "email": 12345},
        {"name": "Meera", "email": "not-an-email"},
    ],
)
def test_invalid_or_missing_fields_raise_value_error(bad_payload):
    svc = StudentService()
    with pytest.raises(ValueError):
        svc.register_student(bad_payload)
