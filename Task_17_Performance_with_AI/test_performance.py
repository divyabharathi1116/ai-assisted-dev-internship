"""Unit tests verifying identical correctness across slow and optimized versions."""

import unittest

from optimized_version import find_duplicates_fast
from slow_version import find_duplicates_slow


class TestDuplicateFinderPerformance(unittest.TestCase):
    """Verify slow and optimized functions return identical results."""

    def assert_both_equal(self, values, expected):
        slow_out = find_duplicates_slow(values)
        fast_out = find_duplicates_fast(values)
        self.assertEqual(slow_out, expected)
        self.assertEqual(fast_out, expected)
        self.assertEqual(slow_out, fast_out)

    def test_1_empty_list(self):
        self.assert_both_equal([], [])

    def test_2_no_duplicates(self):
        self.assert_both_equal([1, 2, 3, 4, 5], [])

    def test_3_duplicate_values(self):
        self.assert_both_equal([4, 2, 7, 2, 9, 4, 1, 7], [4, 2, 7])

    def test_4_repeated_values(self):
        self.assert_both_equal([5, 5, 5, 5, 5], [5])
        self.assert_both_equal([9, 3, 9, 9, 3, 3], [9, 3])

    def test_5_large_sample_input(self):
        large_input = list(range(1500)) + list(range(0, 300))
        expected = list(range(0, 300))
        self.assert_both_equal(large_input, expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
