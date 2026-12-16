"""Automated tests for the FastAPI Student Resource API using TestClient."""

import unittest

from fastapi.testclient import TestClient

from main import app, reset_database


class TestStudentResourceAPI(unittest.TestCase):
    """Verify CRUD endpoints, Pydantic validation, error codes, and /docs."""

    def setUp(self):
        reset_database()
        self.client = TestClient(app)

    def test_1_root_endpoint(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["docs_url"], "/docs")
        self.assertEqual(data["total_resources"], 2)

    def test_2_get_all_resources(self):
        response = self.client.get("/resources")
        self.assertEqual(response.status_code, 200)
        items = response.json()
        self.assertEqual(len(items), 2)
        self.assertEqual(items[0]["title"], "Python Functions and Loops Guide")

    def test_3_get_single_resource_and_missing_id(self):
        ok_res = self.client.get("/resources/1")
        self.assertEqual(ok_res.status_code, 200)
        self.assertEqual(ok_res.json()["id"], 1)

        missing_res = self.client.get("/resources/999")
        self.assertEqual(missing_res.status_code, 404)
        self.assertIn("not found", missing_res.json()["detail"].lower())

        bad_type_res = self.client.get("/resources/abc")
        self.assertEqual(bad_type_res.status_code, 422)

    def test_4_create_resource_and_reject_invalid_or_duplicate(self):
        create_res = self.client.post(
            "/resources",
            json={
                "title": "FastAPI Quick Reference",
                "subject": "Web APIs",
                "description": "Beginner guide to FastAPI routes and Pydantic models.",
                "resource_type": "Cheatsheet",
            },
        )
        self.assertEqual(create_res.status_code, 201)
        created = create_res.json()
        self.assertEqual(created["id"], 3)

        # Duplicate title should return 409 Conflict
        dup_res = self.client.post(
            "/resources",
            json={
                "title": "FastAPI Quick Reference",
                "subject": "Web APIs",
                "description": "Duplicate title check.",
                "resource_type": "Guide",
            },
        )
        self.assertEqual(dup_res.status_code, 409)

        # Whitespace-only title should return 422 validation error
        invalid_res = self.client.post(
            "/resources",
            json={
                "title": "   ",
                "subject": "Python",
                "description": "Invalid blank title.",
                "resource_type": "Guide",
            },
        )
        self.assertEqual(invalid_res.status_code, 422)

    def test_5_update_resource(self):
        update_res = self.client.put(
            "/resources/1",
            json={
                "title": "Python Loops Updated Guide",
                "subject": "Python",
                "description": "Updated beginner notes on loops and functions.",
                "resource_type": "Guide",
            },
        )
        self.assertEqual(update_res.status_code, 200)
        self.assertEqual(update_res.json()["title"], "Python Loops Updated Guide")

        missing_res = self.client.put(
            "/resources/999",
            json={
                "title": "Missing Resource",
                "subject": "Python",
                "description": "Should fail with 404.",
                "resource_type": "Guide",
            },
        )
        self.assertEqual(missing_res.status_code, 404)

    def test_6_delete_resource(self):
        del_res = self.client.delete("/resources/2")
        self.assertEqual(del_res.status_code, 200)
        self.assertIn("deleted successfully", del_res.json()["message"])

        confirm_missing = self.client.get("/resources/2")
        self.assertEqual(confirm_missing.status_code, 404)

        del_missing = self.client.delete("/resources/2")
        self.assertEqual(del_missing.status_code, 404)

    def test_7_interactive_docs_available(self):
        docs_res = self.client.get("/docs")
        self.assertEqual(docs_res.status_code, 200)
        self.assertIn("Swagger UI", docs_res.text)

        openapi_res = self.client.get("/openapi.json")
        self.assertEqual(openapi_res.status_code, 200)
        self.assertEqual(openapi_res.json()["info"]["title"], "Student Resource API")


if __name__ == "__main__":
    unittest.main(verbosity=2)
