# AI Policy and Contributing Rules (`weecology/DeepForest`)

Source verified directly from `https://github.com/weecology/DeepForest/blob/main/CONTRIBUTING.md` and `AGENTS.md`:

## 1. AI-Assisted Contributions Policy (`CONTRIBUTING.md`)
`weecology/DeepForest` **allows** AI-assisted contributions when contributors follow four mandatory rules:
1. **Transparency:** Mention any AI tools used (e.g., GitHub Copilot, ChatGPT, Antigravity) inside the pull request description.
2. **Understanding required:** You must understand every line you submit—do not submit code you cannot explain or debug.
3. **Review and validation:** AI-generated code must be thoroughly reviewed, tested, and validated before submitting.
4. **Context matters:** Suggestions must match DeepForest's architecture, Ruff formatting, docformatter style, and type annotations.

## 2. Pull Request & Quality Rules
- **Discussion first:** For non-trivial changes, comment on the issue first to state your plan.
- **Formatting & linting:** Run `ruff` / `pre-commit run --all-files` (`uv run pre-commit run --all-files`).
- **Tests required:** Add or update `pytest` unit tests and confirm all tests pass locally.
- **PR description sections required:** Problem statement (with issue link), Solution approach, Testing, Breaking changes (if any), and Screenshots/Examples if applicable.
- **Licence:** Contributions are licensed under the **MIT License**.
