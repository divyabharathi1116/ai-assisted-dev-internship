# Proposed AI Tools List (For Team Review)

> **Status:** Proposed evaluation list—**NOT** an assertion that any employer has formally approved these tools. Always verify current vendor terms, workspace plan tier, and privacy toggles before use.

| Tool | Proposed Allowed Use | Required Privacy / Configuration Check |
|---|---|---|
| **GitHub Copilot** | Inline completions, IDE chat, code review assistance | Enable public-code matching filter; verify training opt-out / organization policy controls (`docs.github.com/en/copilot`). |
| **ChatGPT** | Brainstorming, explaining concepts, drafting docs/tests | Disable *"Improve the model for everyone"* in Data Controls on personal plans or use approved commercial workspace without training (`openai.com/policies`). |
| **Google Gemini** | Research, explanations, test ideas, code review | Use approved workspace/cloud tier for project work; do not paste confidential keys or private user data into consumer chat. |
| **Cursor** | Codebase-aware edits, refactoring, test generation | Enable **Privacy Mode** and configure `.cursorignore` to exclude `.env` and secret files (`cursor.com/security`). |
| **Antigravity IDE** | Agentic planning, implementation, test execution, review | Review diffs in Source Control, keep secrets out of prompts, and run automated checks before committing. |
