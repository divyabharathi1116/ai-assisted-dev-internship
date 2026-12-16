import pytest
from career_engine import (
    VALID_BUDGETS,
    VALID_INTERESTS,
    VALID_STREAMS,
    build_career_roadmap,
    validate_student_input,
)


def test_valid_pcm_software_roadmap():
    roadmap = build_career_roadmap(
        {
            "student_name": "Aarav Verma",
            "stream": "Science (PCM)",
            "interest": "Software & Technology",
            "budget": VALID_BUDGETS[0],
            "percentage": "88.5",
        }
    )
    assert roadmap["pathway_title"] == "Software Engineering & Applied AI Track"
    assert len(roadmap["degree_options"]) >= 3
    assert len(roadmap["roadmap_steps"]) == 3
    assert "Rule-based guidance only" in roadmap["disclaimer"]


def test_cross_disciplinary_fallback_roadmap():
    roadmap = build_career_roadmap(
        {
            "student_name": "Meera Nair",
            "stream": "Science (PCM)",
            "interest": "Public Service & Law",
            "budget": VALID_BUDGETS[1],
            "percentage": "72",
        }
    )
    assert "Cross-Disciplinary" in roadmap["pathway_title"]
    assert roadmap["percentage"] == 72.0


def test_empty_student_name_rejected():
    _, errors = validate_student_input(
        {
            "student_name": "   ",
            "stream": VALID_STREAMS[0],
            "interest": VALID_INTERESTS[0],
            "budget": VALID_BUDGETS[0],
            "percentage": "80",
        }
    )
    assert "Student name is required." in errors


def test_invalid_percentage_rejected():
    _, errors = validate_student_input(
        {
            "student_name": "Rohan",
            "stream": VALID_STREAMS[2],
            "interest": VALID_INTERESTS[2],
            "budget": VALID_BUDGETS[0],
            "percentage": "105",
        }
    )
    assert "Percentage must be between 0 and 100." in errors

    _, text_errors = validate_student_input(
        {
            "student_name": "Rohan",
            "stream": VALID_STREAMS[2],
            "interest": VALID_INTERESTS[2],
            "budget": VALID_BUDGETS[0],
            "percentage": "ninety",
        }
    )
    assert any("valid number" in err for err in text_errors)


def test_build_roadmap_raises_value_error_on_invalid_input():
    with pytest.raises(ValueError):
        build_career_roadmap(
            {
                "student_name": "",
                "stream": "Invalid Stream",
                "interest": VALID_INTERESTS[0],
                "budget": VALID_BUDGETS[0],
                "percentage": "-5",
            }
        )
