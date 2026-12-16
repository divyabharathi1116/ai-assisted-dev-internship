"""Phase 2: Tests written BEFORE refactoring to lock in legacy behaviour."""

import pytest

from legacy.marks_calculator_legacy import process_marks


def test_legacy_normal_input():
    res = process_marks([75, 80, 85])
    assert res == {"total": 240.0, "average": 80.0, "grade": "B", "status": "Pass"}


def test_legacy_minimum_and_zero_marks():
    res = process_marks([0, 0, 0])
    assert res == {"total": 0.0, "average": 0.0, "grade": "Fail", "status": "Fail"}


def test_legacy_maximum_marks():
    res = process_marks([100, 100, 100])
    assert res == {"total": 300.0, "average": 100.0, "grade": "A", "status": "Pass"}


@pytest.mark.parametrize(
    "marks,expected_grade,expected_status",
    [
        ([49.99], "Fail", "Fail"),
        ([50.0], "D", "Pass"),
        ([59.99], "D", "Pass"),
        ([60.0], "C", "Pass"),
        ([74.99], "C", "Pass"),
        ([75.0], "B", "Pass"),
        ([89.99], "B", "Pass"),
        ([90.0], "A", "Pass"),
    ],
)
def test_legacy_grade_boundaries(marks, expected_grade, expected_status):
    res = process_marks(marks)
    assert res["grade"] == expected_grade
    assert res["status"] == expected_status


@pytest.mark.parametrize(
    "bad_input",
    [
        [],
        "not a list",
        [True, 80],
        [-1, 50],
        [101, 50],
        ["abc", 50],
        [float("nan")],
    ],
)
def test_legacy_invalid_inputs(bad_input):
    with pytest.raises(ValueError):
        process_marks(bad_input)
