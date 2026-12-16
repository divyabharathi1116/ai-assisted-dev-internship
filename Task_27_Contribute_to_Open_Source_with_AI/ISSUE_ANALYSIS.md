# Issue Analysis – `weecology/DeepForest#797`

- **Issue URL:** https://github.com/weecology/DeepForest/issues/797
- **Issue Title:** `main.deepforest.predict_file should be able to take in a dataframe, not just a csv file.`
- **Status at Inspection (Dec 16, 2026):** Open (labeled `good first issue`)

## 1. Original Problem Observed in `src/deepforest/main.py`
In `src/deepforest/main.py`, `predict_file(self, csv_file, root_dir, crop_model=None)` currently:
1. Only documents and passes `csv_file` into `prediction.FromCSVFile(csv_file=csv_file, root_dir=root_dir, return_metadata=True)`.
2. Has a minor docstring mismatch in `Args:`—it documents an unused `size:` parameter even though `predict_file()` does not accept `size`!

## 2. Why a Small, Focused First Step Makes Sense
Before changing public API signatures (such as renaming `csv_file` with a deprecation warning, which `CONTRIBUTING.md` notes should be discussed first on the issue), a contributor should:
1. Inspect `src/deepforest/predict.py` (`FromCSVFile`) and `src/deepforest/utilities.py` (`read_file`) to see whether `FromCSVFile` already accepts a `pd.DataFrame` or only a file path.
2. Comment on Issue `#797` outlining the proposed small fix (supporting `str | Path | pd.DataFrame` cleanly or fixing the stale `size:` docstring line) and wait for maintainer confirmation before making breaking renames.
