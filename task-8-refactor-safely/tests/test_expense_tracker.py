"""Unit tests for expense_tracker.py written before refactoring."""

import io
import os
import sys
import unittest
from contextlib import redirect_stdout

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from expense_tracker import (
    add_expense,
    calculate_average,
    calculate_total,
    display_expenses,
    find_highest_expense,
    validate_expense,
)


class TestExpenseTracker(unittest.TestCase):
    """Verify core expense tracker behavior and input validation."""

    def test_add_valid_expenses(self):
        """Valid expenses should be added with trimmed descriptions and float amounts."""
        expenses = []
        add_expense(expenses, "  Lunch  ", 12.50)
        add_expense(expenses, "Books", "25")
        self.assertEqual(len(expenses), 2)
        self.assertEqual(expenses[0], {"description": "Lunch", "amount": 12.5})
        self.assertEqual(expenses[1], {"description": "Books", "amount": 25.0})

    def test_calculate_total(self):
        """Total should equal the sum of all expense amounts."""
        expenses = [
            {"description": "Lunch", "amount": 12.5},
            {"description": "Books", "amount": 25.0},
            {"description": "Bus", "amount": 2.5},
        ]
        self.assertAlmostEqual(calculate_total(expenses), 40.0)

    def test_calculate_average(self):
        """Average should equal total divided by number of expenses."""
        expenses = [
            {"description": "Coffee", "amount": 10.0},
            {"description": "Lunch", "amount": 20.0},
            {"description": "Dinner", "amount": 30.0},
        ]
        self.assertAlmostEqual(calculate_average(expenses), 20.0)

    def test_find_highest_expense(self):
        """Highest expense should return the dictionary with the largest amount."""
        expenses = [
            {"description": "Snack", "amount": 4.5},
            {"description": "Textbooks", "amount": 65.0},
            {"description": "Coffee", "amount": 3.75},
        ]
        highest = find_highest_expense(expenses)
        self.assertEqual(highest, {"description": "Textbooks", "amount": 65.0})

    def test_empty_expense_list_handling(self):
        """Empty expense lists should safely return 0.0 / None without crashing."""
        self.assertEqual(calculate_total([]), 0.0)
        self.assertEqual(calculate_average([]), 0.0)
        self.assertIsNone(find_highest_expense([]))

        buffer = io.StringIO()
        with redirect_stdout(buffer):
            display_expenses([])
        self.assertIn("No expenses recorded yet.", buffer.getvalue())

    def test_reject_negative_and_zero_expenses(self):
        """Negative and zero amounts should raise ValueError."""
        expenses = []
        with self.assertRaises(ValueError):
            validate_expense("Lunch", -10)
        with self.assertRaises(ValueError):
            add_expense(expenses, "Lunch", -5.5)
        with self.assertRaises(ValueError):
            add_expense(expenses, "Free", 0)
        self.assertEqual(expenses, [])

    def test_reject_invalid_non_numeric_and_boolean_expenses(self):
        """Non-numeric strings, None, NaN, inf, and booleans should raise ValueError."""
        expenses = []
        for bad_amount in ("abc", None, True, False, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                add_expense(expenses, "Lunch", bad_amount)
        self.assertEqual(expenses, [])

    def test_reject_empty_or_invalid_description(self):
        """Empty, whitespace-only, or non-string descriptions should raise ValueError."""
        expenses = []
        for bad_desc in ("", "   ", None, 123):
            with self.assertRaises(ValueError):
                add_expense(expenses, bad_desc, 10)
        self.assertEqual(expenses, [])

    def test_display_expenses_output(self):
        """Displaying non-empty expenses should include items and total summary."""
        expenses = [
            {"description": "Lunch", "amount": 12.5},
            {"description": "Bus", "amount": 2.5},
        ]
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            display_expenses(expenses)
        output = buffer.getvalue()
        self.assertIn("1. Lunch - $12.50", output)
        self.assertIn("2. Bus - $2.50", output)
        self.assertIn("Total amount: $15.00", output)


if __name__ == "__main__":
    unittest.main()
