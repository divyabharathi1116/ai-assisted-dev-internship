"""Phase 5: Regression tests comparing legacy vs. refactored outputs side by side."""

import pytest

from legacy.marks_calculator_legacy import process_marks as legacy_process
from refactored.marks_calculator import process_marks as refactored_process


@pytest.mark.parametrize(
    "marks",
    [
        [75, 80, 85],
        [0, 0, 0],
        [100, 100, 100],
        [49.99],
        [50.0],
        [59.99],
        [60.0],
        [74.99],
        [75.0],
        [89.99],
        [90.0],
        [90, 95, 93],
        ["80.5", "90.5"],
    ],
)
def test_regression_valid_inputs_match_exactly(marks):
    assert refactored_process(marks) == legacy_process(marks)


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
def test_regression_invalid_inputs_raise_same_error(bad_input):
    with pytest.raises(ValueError):
        legacy_process(bad_input)
    with pytest.raises(ValueError):
        refactored_process(bad_input)
