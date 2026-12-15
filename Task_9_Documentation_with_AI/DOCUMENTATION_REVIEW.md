# Documentation Review – Checking and Correcting AI-Generated Docs

This file records what an AI assistant initially drafted for the Student Grade Calculator documentation, what mistakes or gaps were found during review, and how each point was corrected and verified.

---

## 1. Documentation Points Checked and Corrected

| Area | Initial AI Draft Issue | Correction Made |
|---|---|---|
| **Dependencies (`requirements.txt` & README)** | Draft README told users to run `pip install -r requirements.txt` as if third-party packages were needed. | Clarified that no external packages are required because `main.py` uses Python's standard library only. |
| **Execution command on Windows** | Draft only listed `python main.py`. On this Windows machine, `python` opens the Microsoft Store alias instead of Python 3.15.2. | Added `py main.py` alongside `python main.py` in `README.md` so Windows users can run the script immediately. |
| **Grade thresholds in `API_DOCUMENTATION.md`** | Draft initially guessed `B` started at `80`, whereas `determine_grade()` in `main.py` uses `75` (`>= 75`). | Updated `API_DOCUMENTATION.md` and `README.md` to match the exact `if` conditions in `main.py` (`90`, `75`, `60`, `50`). |
| **Exception & edge-case coverage** | Initial docstrings and API docs did not mention that booleans (`True`/`False`), `NaN`, and `inf` raise `ValueError`. | Verified `validate_mark()` behavior and documented `bool`, `NaN`/`inf`, and `0`–`100` bounds in both docstrings and `API_DOCUMENTATION.md`. |
| **CLI prompts and error messages** | Sample output in the draft skipped invalid-input prompts and slightly paraphrased the report header. | Ran `main.py` in a clean temporary copy with both invalid (`"   "`, `"abc"`, `-5`, `105`) and valid inputs and copied the exact observed output into `README.md`. |

---

## 2. Clean-Copy Setup Verification
To verify that the setup instructions work outside the development folder without relying on local environment leftovers:
1. Copied `Task_9_Documentation_with_AI` into a separate temporary directory (`scratch/task9_clean_test`).
2. Ran `py main.py` inside the clean copy with:
   - Blank student name `"   "` (invalid input test) → displayed `Error: Student name cannot be empty.`
   - Valid name `Aarav`
   - Invalid subject 1 inputs: `"abc"`, `-5`, `105` → displayed meaningful `Error:` messages and re-prompted
   - Valid marks: `90`, `85`, `92`, `88`, `95`
3. Confirmed exact output:
   - `Total Marks: 450.00 / 500`
   - `Average Marks: 90.00`
   - `Grade: A`
4. Removed the temporary copy after verification.

---

## 3. Summary
Reviewing AI-generated documentation against the actual source code and running setup instructions in a clean directory caught mismatched thresholds, misleading install commands, and Windows-specific execution differences before submission.
