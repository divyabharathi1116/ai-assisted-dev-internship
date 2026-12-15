"""Secure Login Backend CLI and automated test runner.

Implements user registration and login using SQLite parameterized queries,
Argon2 password hashing, input validation, and safe error messages.
"""

import sys
import tempfile
import unittest
from pathlib import Path

from database import (
    DEFAULT_DB_PATH,
    DatabaseOperationError,
    DuplicateUsernameError,
    create_user,
    get_user_by_username,
    initialize_database,
)
from security import (
    hash_password,
    validate_login_inputs,
    validate_password,
    validate_username,
    verify_password,
)


def register_user(username, password, db_path=DEFAULT_DB_PATH):
    """Register a new user after validating inputs and hashing the password."""
    try:
        initialize_database(db_path)
        clean_username = validate_username(username)
        clean_password = validate_password(password)
        password_hash = hash_password(clean_password)
        create_user(clean_username, password_hash, db_path=db_path)
        return True, f"User '{clean_username}' registered successfully."
    except (ValueError, DuplicateUsernameError, DatabaseOperationError) as err:
        return False, str(err)


def login_user(username, password, db_path=DEFAULT_DB_PATH):
    """Authenticate an existing user without exposing internal details."""
    try:
        initialize_database(db_path)
        clean_username, raw_password = validate_login_inputs(username, password)
        user = get_user_by_username(clean_username, db_path=db_path)
        if user is None or not verify_password(user["password_hash"], raw_password):
            return False, "Invalid username or password."
        return True, f"Login successful. Welcome, {user['username']}!"
    except ValueError as err:
        return False, str(err)
    except DatabaseOperationError as err:
        return False, str(err)


class TestSecureLoginBackend(unittest.TestCase):
    """Automated security and functional test cases using made-up test users."""

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_dir.name) / "test_users.db"
        initialize_database(self.db_path)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_1_successful_registration(self):
        ok, msg = register_user("sample_user1", "TestPass#2026", db_path=self.db_path)
        self.assertTrue(ok)
        self.assertIn("registered successfully", msg)

    def test_2_successful_login(self):
        register_user("sample_user1", "TestPass#2026", db_path=self.db_path)
        ok, msg = login_user("sample_user1", "TestPass#2026", db_path=self.db_path)
        self.assertTrue(ok)
        self.assertIn("Login successful", msg)

    def test_3_incorrect_password(self):
        register_user("sample_user1", "TestPass#2026", db_path=self.db_path)
        ok, msg = login_user("sample_user1", "WrongPass#999", db_path=self.db_path)
        self.assertFalse(ok)
        self.assertEqual(msg, "Invalid username or password.")

    def test_4_empty_username(self):
        ok_reg, msg_reg = register_user("   ", "TestPass#2026", db_path=self.db_path)
        ok_log, msg_log = login_user("", "TestPass#2026", db_path=self.db_path)
        self.assertFalse(ok_reg)
        self.assertIn("empty", msg_reg.lower())
        self.assertFalse(ok_log)
        self.assertIn("empty", msg_log.lower())

    def test_5_empty_password(self):
        ok_reg, msg_reg = register_user("sample_user2", "", db_path=self.db_path)
        ok_log, msg_log = login_user("sample_user2", "", db_path=self.db_path)
        self.assertFalse(ok_reg)
        self.assertIn("empty", msg_reg.lower())
        self.assertFalse(ok_log)
        self.assertIn("empty", msg_log.lower())

    def test_6_duplicate_username(self):
        register_user("sample_user1", "TestPass#2026", db_path=self.db_path)
        ok, msg = register_user("sample_user1", "AnotherPass#2026", db_path=self.db_path)
        self.assertFalse(ok)
        self.assertEqual(msg, "Username already exists.")

    def test_7_sql_injection_style_input(self):
        register_user("sample_admin", "StrongAdmin#2026", db_path=self.db_path)
        ok, msg = login_user("' OR '1'='1", "anything", db_path=self.db_path)
        self.assertFalse(ok)
        self.assertEqual(msg, "Invalid username or password.")

        # Registration should also reject SQL meta-characters in username.
        ok_reg, _ = register_user("bad'; DROP TABLE users;--", "StrongPass#2026", db_path=self.db_path)
        self.assertFalse(ok_reg)

    def test_8_password_hash_verification(self):
        raw_pw = "TestPass#2026"
        register_user("sample_user3", raw_pw, db_path=self.db_path)
        stored = get_user_by_username("sample_user3", db_path=self.db_path)
        self.assertIsNotNone(stored)
        self.assertNotEqual(stored["password_hash"], raw_pw)
        self.assertTrue(stored["password_hash"].startswith("$argon2"))
        self.assertTrue(verify_password(stored["password_hash"], raw_pw))
        self.assertFalse(verify_password(stored["password_hash"], "WrongPass"))


def main():
    """Run the interactive CLI for the Secure Login Backend."""
    initialize_database()
    print("=== Secure Login Backend ===")

    while True:
        print("\n1. Register")
        print("2. Login")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            username = input("Enter username: ")
            password = input("Enter password (min 8 chars): ")
            _, message = register_user(username, password)
            print(message)
        elif choice == "2":
            username = input("Enter username: ")
            password = input("Enter password: ")
            _, message = login_user(username, password)
            print(message)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    if "--test" in sys.argv:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestSecureLoginBackend)
        result = unittest.TextTestRunner(verbosity=2).run(suite)
        sys.exit(0 if result.wasSuccessful() else 1)
    main()
