"""Authentication, password hashing, and input validation helpers."""

import re

from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerificationError, VerifyMismatchError

from database import DatabaseError, DuplicateEmailError, create_user, get_user_by_email

_hasher = PasswordHasher()
EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def validate_registration(full_name, email, password):
    """Validate registration inputs and return normalized values."""
    clean_name = (full_name or "").strip()
    if len(clean_name) < 2 or len(clean_name) > 80:
        raise ValueError("Full name must be between 2 and 80 characters.")

    clean_email = (email or "").strip().lower()
    if not clean_email or not EMAIL_REGEX.match(clean_email):
        raise ValueError("Please enter a valid email address.")

    if not isinstance(password, str) or len(password) < 8:
        raise ValueError("Password must be at least 8 characters long.")

    return clean_name, clean_email, password


def hash_password(plain_password):
    """Hash a password with Argon2id and an automatic per-password salt."""
    return _hasher.hash(plain_password)


def verify_password(stored_hash, plain_password):
    """Verify a password against an Argon2 hash safely."""
    if not stored_hash or not plain_password:
        return False
    try:
        return _hasher.verify(stored_hash, plain_password)
    except (VerifyMismatchError, InvalidHashError, VerificationError):
        return False


def register_account(full_name, email, password, db_path):
    """Register a user and return (True, user_id) or (False, error_message)."""
    try:
        clean_name, clean_email, valid_password = validate_registration(
            full_name, email, password
        )
        pw_hash = hash_password(valid_password)
        user_id = create_user(clean_name, clean_email, pw_hash, db_path=db_path)
        return True, user_id
    except (ValueError, DuplicateEmailError, DatabaseError) as err:
        return False, str(err)


def authenticate_user(email, password, db_path):
    """Authenticate a user and return (True, user_dict) or (False, error_message)."""
    clean_email = (email or "").strip().lower()
    if not clean_email or not password:
        return False, "Email and password are required."

    try:
        user = get_user_by_email(clean_email, db_path=db_path)
    except DatabaseError as err:
        return False, str(err)

    if not user or not verify_password(user["password_hash"], password):
        return False, "Invalid email or password."

    return True, {"id": user["id"], "full_name": user["full_name"], "email": user["email"]}
