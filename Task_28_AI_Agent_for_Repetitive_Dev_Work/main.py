"""CLI entry point for the AI-Assisted Changelog Generator."""

import argparse
from pathlib import Path

from ai_service import enhance_changelog_with_ai
from git_reader import read_commits_from_file, read_commits_from_git
from review import review_entries_interactive

OUTPUT_DIR = Path(__file__).with_name("output")


def main():
    parser = argparse.ArgumentParser(
        description="Generate a Markdown changelog draft from Git commits with human review."
    )
    parser.add_argument("--repo", default=None, help="Path to Git repository")
    parser.add_argument("--file", default="sample_commits.txt", help="Path to commit list file")
    parser.add_argument("--limit", type=int, default=15, help="Number of Git commits to read")
    parser.add_argument("--version", default="Unreleased", help="Changelog version heading")
    parser.add_argument("--no-interactive", action="store_true", help="Skip interactive prompts and print draft")
    args = parser.parse_args()

    if args.repo:
        commits = read_commits_from_git(args.repo, limit=args.limit)
    else:
        commits = read_commits_from_file(args.file)

    draft, used_ai, note = enhance_changelog_with_ai(commits, version_label=args.version)
    print(f"Status: {note}")
    print("\n--- Generated Draft ---\n")
    print(draft)

    if args.no_interactive:
        print("Skipped interactive review (--no-interactive). Draft was not saved as final.")
        return

    review_result = review_entries_interactive(draft)
    if not review_result["approved"]:
        print("Changelog rejected by reviewer. Nothing saved or published.")
        return

    OUTPUT_DIR.mkdir(exist_ok=True)
    out_file = OUTPUT_DIR / "CHANGELOG_REVIEWED.md"
    out_file.write_text(review_result["text"], encoding="utf-8")
    print(f"Approved changelog saved to: {out_file}")
    print("Note: Nothing was committed or pushed automatically.")


if __name__ == "__main__":
    main()
