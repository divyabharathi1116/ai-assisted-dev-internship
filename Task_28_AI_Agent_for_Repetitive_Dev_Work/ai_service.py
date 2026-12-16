"""Optional AI enhancement service with safe rule-based fallback."""

import os
import requests

from changelog_generator import build_rule_based_changelog


def enhance_changelog_with_ai(
    commits,
    version_label="Unreleased",
    api_key=None,
    api_url=None,
    model=None,
    requester=None,
):
    """Return (markdown_text, used_ai, status_note).

    Falls back to rule-based generation whenever no API key is configured
    or if the external AI API request fails.
    """
    rule_based_draft = build_rule_based_changelog(commits, version_label=version_label)

    if not commits:
        return rule_based_draft, False, "Empty commit history; returned empty rule-based draft."

    resolved_key = (api_key if api_key is not None else os.getenv("AI_API_KEY", "")).strip()
    resolved_url = (api_url or os.getenv("AI_API_URL", "https://api.openai.com/v1/chat/completions")).strip()
    resolved_model = (model or os.getenv("AI_MODEL", "gpt-4o-mini")).strip()

    if not resolved_key:
        return (
            rule_based_draft,
            False,
            "No AI_API_KEY configured. Used rule-based Python fallback (NOT AI-generated).",
        )

    http = requester or requests
    prompt = (
        "Improve the wording of this Markdown changelog draft without inventing changes "
        "or removing commit hashes:\n\n" + rule_based_draft
    )

    try:
        response = http.post(
            resolved_url,
            headers={
                "Authorization": f"Bearer {resolved_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": resolved_model,
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.2,
            },
            timeout=8,
        )
        if response.status_code != 200:
            return (
                rule_based_draft,
                False,
                f"AI API returned HTTP {response.status_code}. Used rule-based fallback instead.",
            )

        payload = response.json()
        content = payload["choices"][0]["message"]["content"].strip()
        if not content:
            return (
                rule_based_draft,
                False,
                "AI API returned empty content. Used rule-based fallback instead.",
            )

        header = "> **Generation Mode:** AI-assisted draft (requires human review before acceptance).\n\n"
        return header + content + "\n", True, "AI draft generated successfully."
    except (requests.RequestException, KeyError, IndexError, TypeError, ValueError) as exc:
        return (
            rule_based_draft,
            False,
            f"AI API request failed ({exc.__class__.__name__}). Used rule-based fallback instead.",
        )
