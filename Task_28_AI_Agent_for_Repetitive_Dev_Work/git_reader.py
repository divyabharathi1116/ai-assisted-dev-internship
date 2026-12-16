"""Read and parse Git commit history from a repository or commit text file."""

from pathlib import Path
import subprocess


def parse_commit_lines(raw_text):
    """Parse lines formatted as 'hash|message' or plain commit messages."""
    commits = []
    for raw_line in (raw_text or "").splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if "|" in line:
            commit_hash, message = line.split("|", 1)
            commits.append(
                {
                    "hash": commit_hash.strip()[:7] or "unknown",
                    "message": message.strip(),
                }
            )
        else:
            commits.append({"hash": "manual", "message": line})
    return [c for c in commits if c["message"]]


def read_commits_from_file(file_path):
    """Read commits from a local text file such as sample_commits.txt."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Commit file not found: {file_path}")
    return parse_commit_lines(path.read_text(encoding="utf-8"))


def read_commits_from_git(repo_path=".", limit=20):
    """Read recent commits from a Git repository using git log (read-only)."""
    if not isinstance(limit, int) or isinstance(limit, bool) or limit < 1:
        raise ValueError("Commit limit must be a positive integer.")

    result = subprocess.run(
        ["git", "-C", str(repo_path), "log", f"-n{limit}", "--pretty=format:%h|%s"],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "Unable to read Git commit history.")

    return parse_commit_lines(result.stdout)
