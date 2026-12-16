# Pull Request Description Draft (`weecology/DeepForest#797`)

> **Submitted PR URL:** `[INSERT REAL PR URL AFTER SUBMITTING]`  
> **Status:** Draft prepared — **not yet submitted** (waiting for your manual fork, local test run, and approval).

---

## Problem Statement
Closes #797 (`https://github.com/weecology/DeepForest/issues/797`).  
`main.deepforest.predict_file()` currently assumes a CSV file path (`csv_file`) and its docstring also documents an unused `size` parameter.

## Proposed Change
- Update `predict_file()` (and supporting dataset/prediction helper if needed) to support `pandas.DataFrame` inputs cleanly while preserving backwards compatibility for CSV file paths.
- Update the `predict_file()` docstring to accurately reflect parameters and remove the stale `size` entry.
- Add unit tests verifying both CSV path and DataFrame inputs.

## Files Changed
*(Update exact file paths after implementing in your fork)*
- `src/deepforest/main.py`
- `tests/...`

## Tests Performed
*(Run locally in your fork and paste actual commands + pass counts before submitting)*
- `uv run pytest -v` — *(pending local run)*
- `uv run pre-commit run --all-files` — *(pending local run)*

## AI Assistance Disclosure
*(Required by `weecology/DeepForest/CONTRIBUTING.md`)*  
AI coding assistance was used to analyze Issue `#797`, review `CONTRIBUTING.md` requirements, and draft this PR description. All code changes, edge cases, and local tests will be personally reviewed and verified before submission.
