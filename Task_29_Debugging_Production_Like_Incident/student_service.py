"""Student registration service (fixed version with validation and normalization)."""

import re

EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


class DuplicateStudentError(Exception):
    """Raised when an email address (case-insensitive) is already registered."""


class StudentService:
    """In-memory student registry with strict input validation."""

    def __init__(self):
        self._students = []

    def register_student(self, payload):
        """Validate payload, prevent case-insensitive duplicates, and register student."""
        if not isinstance(payload, dict):
            raise ValueError("Request body must be a JSON object.")

        raw_name = payload.get("name")
        raw_email = payload.get("email")

        if not isinstance(raw_name, str) or not raw_name.strip():
            raise ValueError("Student name must be a non-empty string.")

        if not isinstance(raw_email, str) or not raw_email.strip():
            raise ValueError("Student email must be a non-empty string.")

        name = raw_name.strip()
        email = raw_email.strip().lower()

        if not EMAIL_REGEX.match(email):
            raise ValueError("Please provide a valid email address.")

        for student in self._students:
            if student["email"] == email:
                raise DuplicateStudentError("A student with this email is already registered.")

        record = {
            "id": len(self._students) + 1,
            "name": name,
            "email": email,
        }
        self._students.append(record)
        return record

    def list_students(self):
        """Return a shallow copy of registered student records."""
        return list(self._students)
