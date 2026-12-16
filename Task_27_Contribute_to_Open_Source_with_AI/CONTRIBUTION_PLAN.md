# Contribution Plan – `weecology/DeepForest#797`

## 1. Proposed Scope (Small & Focused)
- Keep the contribution tightly scoped to Issue `#797`:
  - Option A (Code + Test): Allow `predict_file()` / `FromCSVFile()` to accept either a CSV path or a `pandas.DataFrame` without breaking existing `csv_file=` callers, and add a focused `pytest` unit test.
  - Option B (Docstring cleanup alongside): Remove the stale `size:` parameter line in `predict_file()`'s docstring and clarify supported input types.

## 2. Step-by-Step Git Workflow (To Execute Manually When Ready)
1. **Fork on GitHub:** Visit https://github.com/weecology/DeepForest and click **Fork**.
2. **Clone your fork locally (outside `ai-assisted-dev-internship`):**
   ```powershell
   git clone https://github.com/<your-github-username>/DeepForest.git
   cd DeepForest
   git remote add upstream https://github.com/weecology/DeepForest.git
   ```
3. **Create a dedicated feature branch:**
   ```powershell
   git checkout -b fix/issue-797-predict-file-dataframe
   ```
4. **Set up dev environment (`uv` per `AGENTS.md`):**
   ```powershell
   uv sync --all-extras --dev
   ```
5. **Implement the focused change + unit test, then run checks:**
   ```powershell
   uv run pytest -v
   uv run pre-commit run --all-files
   ```
6. **Commit, push to your fork, and open the PR:**
   ```powershell
   git status
   git add src/deepforest/main.py tests/
   git commit -m "Support DataFrame input in predict_file (#797)"
   git push -u origin fix/issue-797-predict-file-dataframe
   ```
   Then open a Pull Request on GitHub against `weecology/DeepForest:main` using `PULL_REQUEST_DESCRIPTION.md`.
