"""Unit tests for the calculate_average function in main.py."""

import unittest

from main import calculate_average


class TestCalculateAverage(unittest.TestCase):
    """Test cases for calculate_average."""

    # ------------------------------------------------------------------
    # Initial unit tests (generated with AI assistance)
    # ------------------------------------------------------------------

    def test_normal_marks(self):
        """Average of normal integer marks [80, 90, 100] should be 90."""
        self.assertEqual(calculate_average([80, 90, 100]), 90)

    def test_all_zero_marks(self):
        """Average of all zero marks should be 0."""
        self.assertEqual(calculate_average([0, 0, 0]), 0)

    def test_all_hundred_marks(self):
        """Average of all 100 marks should be 100."""
        self.assertEqual(calculate_average([100, 100, 100]), 100)

    def test_single_mark(self):
        """Average of a single mark [75] should be 75."""
        self.assertEqual(calculate_average([75]), 75)

    def test_decimal_marks(self):
        """Average of decimal marks [80.5, 90.5] should be 85.5."""
        self.assertAlmostEqual(calculate_average([80.5, 90.5]), 85.5)

    def test_empty_list_raises_value_error(self):
        """Empty list should raise ValueError."""
        with self.assertRaises(ValueError):
            calculate_average([])

    def test_negative_mark_raises_value_error(self):
        """A negative mark in the list should raise ValueError."""
        with self.assertRaises(ValueError):
            calculate_average([80, -5, 90])

    def test_mark_above_hundred_raises_value_error(self):
        """A mark greater than 100 should raise ValueError."""
        with self.assertRaises(ValueError):
            calculate_average([80, 105, 90])

    def test_invalid_text_input_raises_value_error(self):
        """Text inside the marks list should raise ValueError."""
        with self.assertRaises(ValueError):
            calculate_average(["abc", 90])

    # ------------------------------------------------------------------
    # Additional edge cases added after test review
    # ------------------------------------------------------------------

    def test_non_list_text_input_raises_value_error(self):
        """Passing a plain string instead of a list should raise ValueError."""
        with self.assertRaises(ValueError):
            calculate_average("90")

    def test_boolean_in_marks_raises_value_error(self):
        """Booleans should be rejected even though bool subclasses int."""
        with self.assertRaises(ValueError):
            calculate_average([True, 90])

    def test_boundary_invalid_decimals_raise_value_error(self):
        """Marks just outside 0..100 (e.g., -0.01 and 100.01) should raise ValueError."""
        with self.assertRaises(ValueError):
            calculate_average([-0.01, 50])
        with self.assertRaises(ValueError):
            calculate_average([50, 100.01])

    def test_mixed_valid_boundaries(self):
        """Boundary marks 0 and 100 together should average to 50."""
        self.assertEqual(calculate_average([0, 100]), 50)

    def test_invalid_element_at_end_raises_value_error(self):
        """Validation should check every item, even if the invalid item is last."""
        with self.assertRaises(ValueError):
            calculate_average([80, 90, "invalid"])

    def test_repeating_decimal_average(self):
        """Repeating decimals should be accurately calculated."""
        self.assertAlmostEqual(calculate_average([90, 95, 93]), 92.6666667, places=6)


if __name__ == "__main__":
    unittest.main()
