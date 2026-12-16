"""Shared pytest runner for Version B (ai_version/grade_calculator.py)."""

import json
from pathlib import Path
import pytest

from ai_version.grade_calculator import calculate_student_grades

CASES_FILE = Path(__file__).with_name("shared_test_cases.json")
SHARED_CASES = json.loads(CASES_FILE.read_text(encoding="utf-8"))


@pytest.mark.parametrize("case", SHARED_CASES, ids=[c["name"] for c in SHARED_CASES])
def test_ai_version(case):
    if case["expect_error"]:
        with pytest.raises(ValueError):
            calculate_student_grades(case["marks"])
    else:
        assert calculate_student_grades(case["marks"]) == case["expected"]
