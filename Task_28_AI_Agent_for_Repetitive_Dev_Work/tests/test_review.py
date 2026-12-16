"""Tests for human-in-the-loop review workflow."""

from review import review_entries_interactive


SAMPLE_DRAFT = """# Changelog (Unreleased)

## Features
- feat: add search (`abc1234`)

## Fixes
- fix: handle empty input (`def5678`)
"""


def test_human_approval_edit_and_rejection():
    answers = iter(["e", "Add search filter for tasks", "r", "yes"])
    result = review_entries_interactive(
        SAMPLE_DRAFT,
        input_fn=lambda _: next(answers),
        print_fn=lambda _: None,
    )
    assert result["approved"] is True
    assert result["edited_count"] == 1
    assert result["rejected_count"] == 1
    assert "- Add search filter for tasks" in result["text"]
    assert "handle empty input" not in result["text"]


def test_human_rejects_final_changelog():
    answers = iter(["a", "a", "no"])
    result = review_entries_interactive(
        SAMPLE_DRAFT,
        input_fn=lambda _: next(answers),
        print_fn=lambda _: None,
    )
    assert result["approved"] is False
    assert result["accepted_count"] == 2
