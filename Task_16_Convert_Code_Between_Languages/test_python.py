"""Run shared test_cases.json against python_version.py."""

import json
from pathlib import Path
import unittest

from python_version import calculate_grade_report

TEST_CASES_PATH = Path(__file__).with_name("test_cases.json")


class TestPythonGradeCalculator(unittest.TestCase):
    """Verify Python implementation matches all shared test cases."""

    def test_shared_cases(self):
        cases = json.loads(TEST_CASES_PATH.read_text(encoding="utf-8"))
        for case in cases:
            with self.subTest(case=case["name"]):
                if case["expectError"]:
                    with self.assertRaises(ValueError):
                        calculate_grade_report(case["marks"])
                else:
                    result = calculate_grade_report(case["marks"])
                    self.assertEqual(result["total"], case["expected"]["total"])
                    self.assertAlmostEqual(result["average"], case["expected"]["average"], places=2)
                    self.assertEqual(result["grade"], case["expected"]["grade"])
                    print(f"[PASS] {case['name']}: {result}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
