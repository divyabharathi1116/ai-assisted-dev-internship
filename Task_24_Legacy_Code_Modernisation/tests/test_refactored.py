"""Phase 3-4: Unit tests for the refactored and type-annotated marks calculator."""

import pytest

from refactored.marks_calculator import (
    calculate_average,
    calculate_total,
    determine_grade,
    determine_status,
    process_marks,
)


def test_refactored_normal_and_boundaries():
    assert process_marks([75, 80, 85]) == {
        "total": 240.0,
        "average": 80.0,
        "grade": "B",
        "status": "Pass",
    }
    assert process_marks([0, 0, 0]) == {
        "total": 0.0,
        "average": 0.0,
        "grade": "Fail",
        "status": "Fail",
    }
    assert process_marks([100, 100, 100]) == {
        "total": 300.0,
        "average": 100.0,
        "grade": "A",
        "status": "Pass",
    }


def test_refactored_helper_functions():
    assert calculate_total([80.5, 90.5]) == 171.0
    assert calculate_average([80.5, 90.5]) == 85.5
    assert determine_grade(89.99) == "B"
    assert determine_grade(90.0) == "A"
    assert determine_status(49.99) == "Fail"
    assert determine_status(50.0) == "Pass"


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
        [float("inf")],
    ],
)
def test_refactored_invalid_inputs(bad_input):
    with pytest.raises(ValueError):
        process_marks(bad_input)
