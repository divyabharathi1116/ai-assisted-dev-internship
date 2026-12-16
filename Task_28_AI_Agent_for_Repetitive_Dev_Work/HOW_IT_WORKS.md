# How the Changelog Agent Works

## Ordinary Python Logic vs. Optional AI
1. **Reading commits (`git_reader.py` — 100% Python):** Uses `subprocess.run(["git", ...])` (read-only `git log`) or reads `sample_commits.txt`.
2. **Categorizing commits (`changelog_generator.py` — 100% Python):** Groups messages into `Features`, `Fixes`, `Documentation`, and `Maintenance` using explicit prefix/keyword rules and builds a fallback Markdown draft clearly labelled as rule-based.
3. **Optional AI wording polish (`ai_service.py` — Optional External API):** Only runs if `AI_API_KEY` is configured via environment variables / `.env`. If missing or if the API request fails, falls back safely to the Python rule-based draft.
4. **Human review gate (`review.py` — Mandatory Human Step):** Prompts the developer to approve (`a`), edit (`e`), or reject (`r`) every bullet before saving anything to `output/CHANGELOG_REVIEWED.md`. Never commits or publishes automatically.

## Limitations of AI-Generated Changelogs
- AI can reword a commit message inaccurately and invent scope not present in the actual diff.
- Unclear commit messages (like `"random messy commit message without prefix"`) still require a human reviewer who remembers what actually changed.
- Without an API key, the tool relies on simple prefix heuristics rather than semantic understanding.
