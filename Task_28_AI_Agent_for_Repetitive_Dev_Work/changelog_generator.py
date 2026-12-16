"""Categorize commits and format a Markdown changelog draft using ordinary Python logic."""

CATEGORIES = ("Features", "Fixes", "Documentation", "Maintenance")


def categorize_commit(message):
    """Assign a commit message to Features, Fixes, Documentation, or Maintenance."""
    lower = (message or "").strip().lower()

    if lower.startswith(("feat", "add ", "implement ", "create ")):
        return "Features"
    if lower.startswith(("fix", "bugfix", "hotfix", "patch ")) or "bug" in lower or "error" in lower:
        return "Fixes"
    if lower.startswith(("docs", "doc:", "readme")) or "documentation" in lower or "readme" in lower:
        return "Documentation"
    return "Maintenance"


def group_commits(commits):
    """Group commit dictionaries into the four changelog categories."""
    grouped = {category: [] for category in CATEGORIES}
    for commit in commits:
        msg = (commit.get("message") or "").strip()
        if not msg:
            continue
        category = categorize_commit(msg)
        grouped[category].append(
            {"hash": commit.get("hash", "unknown"), "message": msg}
        )
    return grouped


def build_rule_based_changelog(commits, version_label="Unreleased"):
    """Build a structured Markdown changelog draft without calling an AI API."""
    if not commits:
        return (
            f"# Changelog ({version_label})\n\n"
            "> **Generation Mode:** Rule-based Python fallback (not AI-generated).\n\n"
            "No commits found to include in this changelog.\n"
        )

    grouped = group_commits(commits)
    lines = [
        f"# Changelog ({version_label})",
        "",
        "> **Generation Mode:** Rule-based Python fallback (not AI-generated).",
        "",
    ]

    for category in CATEGORIES:
        entries = grouped[category]
        if not entries:
            continue
        lines.append(f"## {category}")
        for item in entries:
            lines.append(f"- {item['message']} (`{item['hash']}`)")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"
