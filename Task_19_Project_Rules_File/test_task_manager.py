"""Unit tests for Student Task Manager following AGENTS.md testing rules."""

import unittest

from task_manager import (
    add_task,
    complete_task,
    format_tasks,
    get_all_tasks,
    search_tasks,
)


class TestStudentTaskManager(unittest.TestCase):
    """Verify valid, empty, and invalid inputs across all task operations."""

    def test_1_add_valid_task(self):
        tasks = []
        created = add_task(tasks, "  Finish Python notes  ")
        self.assertEqual(created, {"id": 1, "title": "Finish Python notes", "completed": False})
        self.assertEqual(len(tasks), 1)

    def test_2_reject_empty_and_invalid_task_title(self):
        tasks = []
        for bad_title in ("", "   ", None, 123):
            with self.assertRaises(ValueError):
                add_task(tasks, bad_title)
        self.assertEqual(tasks, [])

    def test_3_display_tasks_and_empty_message(self):
        tasks = []
        self.assertEqual(format_tasks(get_all_tasks(tasks)), "No tasks available yet.")
        add_task(tasks, "Read SQL chapter")
        output = format_tasks(get_all_tasks(tasks))
        self.assertIn("1. [Pending] Read SQL chapter", output)

    def test_4_complete_task_and_invalid_ids(self):
        tasks = []
        add_task(tasks, "Write unit tests")
        updated = complete_task(tasks, 1)
        self.assertTrue(updated["completed"])
        self.assertIn("1. [Completed] Write unit tests", format_tasks(tasks))

        for bad_id in (99, 0, -1, True, "1"):
            with self.assertRaises(ValueError):
                complete_task(tasks, bad_id)

    def test_5_search_existing_task(self):
        tasks = []
        add_task(tasks, "Practice Python Loops")
        add_task(tasks, "Review SQL Joins")
        matches = search_tasks(tasks, "python")
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0]["title"], "Practice Python Loops")

    def test_6_search_missing_task(self):
        tasks = []
        add_task(tasks, "Practice Python Loops")
        matches = search_tasks(tasks, "biology")
        self.assertEqual(matches, [])
        self.assertEqual(
            format_tasks(matches, empty_message="No matching tasks found."),
            "No matching tasks found.",
        )

    def test_7_search_empty_or_invalid_term(self):
        tasks = []
        add_task(tasks, "Practice Python Loops")
        for bad_query in ("", "   ", None):
            with self.assertRaises(ValueError):
                search_tasks(tasks, bad_query)


if __name__ == "__main__":
    unittest.main(verbosity=2)
