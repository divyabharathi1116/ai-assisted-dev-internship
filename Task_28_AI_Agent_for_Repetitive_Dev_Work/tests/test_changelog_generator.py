"""Tests for changelog_generator.py and ai_service.py fallback behavior."""

from unittest.mock import Mock
import requests

from ai_service import enhance_changelog_with_ai
from changelog_generator import build_rule_based_changelog, categorize_commit


def test_empty_commit_history():
    draft = build_rule_based_changelog([])
    assert "No commits found" in draft
    assert "not AI-generated" in draft


def test_valid_and_unexpected_commit_categorization():
    assert categorize_commit("feat: add login") == "Features"
    assert categorize_commit("bugfix: handle negative input") == "Fixes"
    assert categorize_commit("docs: update README") == "Documentation"
    assert categorize_commit("random commit without prefix") == "Maintenance"


def test_missing_api_key_uses_rule_based_fallback():
    commits = [{"hash": "a1b2c3d", "message": "feat: add search"}]
    draft, used_ai, note = enhance_changelog_with_ai(commits, api_key="")
    assert used_ai is False
    assert "NOT AI-generated" in note
    assert "## Features" in draft
    assert "feat: add search" in draft


def test_api_failure_falls_back_cleanly():
    commits = [{"hash": "a1b2c3d", "message": "fix: handle crash"}]
    mock_http = Mock()
    mock_http.post.side_effect = requests.Timeout("API timed out")

    draft, used_ai, note = enhance_changelog_with_ai(
        commits, api_key="fake-test-key", requester=mock_http
    )
    assert used_ai is False
    assert "fallback" in note.lower()
    assert "## Fixes" in draft
