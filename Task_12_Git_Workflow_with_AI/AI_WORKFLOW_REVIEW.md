# AI Workflow Review – Evaluating AI-Generated Git Messages & PRs

## 1. How AI Helped Generate Commit Messages
AI coding assistants can read staged changes (`git diff --cached`) and quickly suggest concise, action-oriented commit titles (such as `"Validate student name and 0-100 subject marks"` instead of `"fix"`). This saves time and encourages consistent imperative phrasing.

## 2. How AI Helped Draft the Pull Request Description
Given the feature scenario (`"Add input validation to the Student Grade Calculator"`), AI structured a complete PR description with sections for feature summary, changed files, reason for the change, testing notes, and a reviewer checklist.

## 3. Corrections Made to AI-Generated Output
- **Removed inaccurate scope claims:** Prevented exaggerated AI phrases (such as claiming a full rewrite or external dependencies when only input validation changed).
- **Verified exact file names and test commands:** Replaced generic placeholders (`python app.py`) with exact project paths and verified Windows commands (`py main.py`).
- **Removed unverified test claims:** Checked that the "Testing Performed" section listed only the exact inputs and outputs observed during real execution.

## 4. Why AI-Generated Messages Must Be Verified
AI does not automatically run your test suite or know your team's real intent unless you check the diff. Unreviewed AI commit messages or PR summaries can claim tests passed when they were never run, or describe behavior that differs from the actual code.

## 5. Why Developers Are Responsible for Every Line They Merge
Whether code, a commit message, or a PR description was drafted by a human or an AI tool, the author who commits and merges it owns the result in production. Always inspect `git diff` before staging, check for accidental secrets (`API keys`, `.env`, `users.db`), and confirm the change matches the task scope.

## 6. Why Testing and Code Review Are Important
- **Testing** proves the code behaves correctly on both valid and invalid inputs after edits.
- **Code review** catches subtle logic bugs, security flaws, unclear naming, and missing documentation before code reaches `main`.
