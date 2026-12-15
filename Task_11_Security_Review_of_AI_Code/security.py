"""Security utilities for input validation and Argon2 password hashing."""

import re

from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerificationError, VerifyMismatchError

# Create a single PasswordHasher configured with Argon2id defaults.
_password_hasher = PasswordHasher()

USERNAME_PATTERN = re.compile(r"^[A-Za-z0-9_.-]{3,30}$")


def validate_username(username):
    """Validate and normalize a username for registration.

    Args:
        username (str): Raw username input.

    Returns:
        str: Trimmed, validated username.

    Raises:
        ValueError: If username is empty, wrong length, or contains unsafe characters.
    """
    if not isinstance(username, str):
        raise ValueError("Username must be text.")

    cleaned = username.strip()
    if not cleaned:
        raise ValueError("Username cannot be empty.")

    if not USERNAME_PATTERN.match(cleaned):
        raise ValueError(
            "Username must be 3-30 characters and use only letters, numbers, '.', '_', or '-'."
        )

    return cleaned


def validate_password(password):
    """Validate a password during user registration.

    Args:
        password (str): Raw password input.

    Returns:
        str: Validated password (not stripped, because spaces may be intentional).

    Raises:
        ValueError: If password is not a string, is empty, or is under 8 characters.
    """
    if not isinstance(password, str) or not password.strip():
        raise ValueError("Password cannot be empty.")

    if len(password) < 8:
        raise ValueError("Password must be at least 8 characters long.")

    return password


def validate_login_inputs(username, password):
    """Ensure login username and password are non-empty strings.

    Note: Login intentionally passes the trimmed username as a literal parameter
    to a parameterized SQL query so injection payloads safely fail authentication.
    """
    if not isinstance(username, str) or not username.strip():
        raise ValueError("Username cannot be empty.")

    if not isinstance(password, str) or not password:
        raise ValueError("Password cannot be empty.")

    return username.strip(), password


def hash_password(plain_password):
    """Hash a plain-text password using Argon2id with a unique random salt."""
    validated = validate_password(plain_password)
    return _password_hasher.hash(validated)


def verify_password(stored_hash, plain_password):
    """Verify a plain-text password against a stored Argon2 password hash."""
    if not stored_hash or not isinstance(plain_password, str) or not plain_password:
        return False

    try:
        return _password_hasher.verify(stored_hash, plain_password)
    except (VerifyMismatchError, InvalidHashError, VerificationError):
        return False
