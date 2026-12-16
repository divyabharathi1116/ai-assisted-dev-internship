# Human Review Guide & Checklist

Before accepting any changelog entry into `output/CHANGELOG_REVIEWED.md`:
- [ ] Every bullet matches an actual commit hash (`git log`) and does not exaggerate what changed.
- [ ] Internal/messy commits (`chore:`, `wip`, temporary fixes) are edited or rejected (`r`) if not relevant to end users.
- [ ] Breaking changes or upgrade notes are stated clearly and accurately.
- [ ] No passwords, API keys, internal server paths, or personal emails appear in the changelog.
- [ ] The header honestly reflects whether the draft came from the rule-based fallback or an AI model.
