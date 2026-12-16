"""Tests for git_reader.py."""

import pytest

from git_reader import parse_commit_lines, read_commits_from_file, read_commits_from_git


def test_parse_empty_commits():
    assert parse_commit_lines("") == []
    assert parse_commit_lines("\n   \n") == []


def test_parse_valid_and_unexpected_formats():
    raw = "abc1234|feat: add login\nplain commit without pipe\n"
    commits = parse_commit_lines(raw)
    assert len(commits) == 2
    assert commits[0] == {"hash": "abc1234", "message": "feat: add login"}
    assert commits[1] == {"hash": "manual", "message": "plain commit without pipe"}


def test_read_sample_commits_file():
    commits = read_commits_from_file("sample_commits.txt")
    assert len(commits) >= 5


def test_read_commits_from_missing_git_repo_raises(tmp_path):
    with pytest.raises(RuntimeError):
        read_commits_from_git(tmp_path)
