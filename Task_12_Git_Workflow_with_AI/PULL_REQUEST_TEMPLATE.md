# Pull Request Template & Example Scenario

## Part 1: Reusable Pull Request Template

```markdown
## Pull Request Title
<!-- Short, specific title summarizing the change -->

## Feature Description
<!-- What does this PR add, fix, or improve? -->

## Changes Made
- <!-- File or function changed -->
- <!-- Supporting tests or documentation updated -->

## Reason for the Changes
<!-- Why was this change needed? -->

## Testing Performed
- <!-- Commands run and observed results (do not invent unrun tests) -->

## Screenshots
<!-- Attach terminal/UI screenshots if applicable, or state N/A -->

## AI Assistance Disclosure
<!-- Describe how AI tools assisted and how you reviewed/verified the output -->

## Reviewer Checklist
- [ ] Code is clean, readable, and follows project conventions
- [ ] All edge cases and invalid inputs are handled safely
- [ ] Tests were run and all checks pass
- [ ] Documentation / README was updated if needed
- [ ] No passwords, API keys, tokens, or personal data were committed
```

---

## Part 2: Example Feature Scenario

**Scenario:** *"Add input validation to the Student Grade Calculator."*

### 1. Original Feature Problem
In an initial Student Grade Calculator prototype, entering text (`"abc"`), negative numbers (`-5`), marks above `100` (`105`), or an empty student name caused either a `ValueError` crash or an inaccurate total/average report.

### 2. Proposed Improvement
Add a dedicated `validate_mark()` function and input loops that reject empty names, non-numeric values, booleans, `NaN`/`inf`, and marks outside `0`–`100`, displaying clear error messages and re-prompting safely.

### 3. Feature Branch Name
`feature/student-grade-input-validation`

### 4. Example Git Commit Messages
1. `Add validate_mark function for 0-100 numeric checks`
2. `Re-prompt on empty student name and invalid subject marks`
3. `Update README with invalid-input sample output`

### 5. Pull Request Description (Filled Template)

> **Pull Request Title:** Add input validation to the Student Grade Calculator
>
> **Feature Description:**  
> Adds strict validation for student names and subject marks (`0` to `100`) so invalid user input no longer crashes the CLI or skews grade calculations.
>
> **Changes Made:**
> - Added `validate_mark()` in `main.py` to reject non-numeric strings, booleans, `NaN`/`inf`, and values outside `0`–`100`.
> - Updated `get_subject_marks()` and `main()` to display helpful `Error:` messages and re-prompt cleanly.
> - Updated `README.md` and `API_DOCUMENTATION.md` with validation rules and sample error output.
>
> **Reason for the Changes:**  
> Beginners testing CLI programs frequently mistype letters or out-of-range numbers; graceful error messages keep the app usable and accurate.
>
> **Testing Performed:**  
> - Ran `py main.py` in a clean folder copy with blank name (`"   "`), `"abc"`, `-5`, `105`, and valid marks `[90, 85, 92, 88, 95]`.
> - Confirmed all invalid inputs printed clear error messages and valid marks produced `Total Marks: 450.00 / 500`, `Average Marks: 90.00`, `Grade: A`.
>
> **Screenshots:**  
> *(Attach real terminal screenshot in `screenshots/` before merging if required by reviewer.)*
>
> **AI Assistance Disclosure:**  
> Used an AI coding assistant to draft the validation edge cases, commit messages, and PR summary; reviewed every line against `main.py` and verified behavior in PowerShell.
>
> **Reviewer Checklist:**
> - [x] Code is clean, readable, and follows project conventions
> - [x] All edge cases and invalid inputs are handled safely
> - [x] Tests were run and all checks pass
> - [x] Documentation / README was updated if needed
> - [x] No passwords, API keys, tokens, or personal data were committed

### 6. Testing Performed
Executed invalid inputs (`"   "`, `"abc"`, `-5`, `105`) followed by valid inputs (`90`, `85`, `92`, `88`, `95`), confirming zero crashes and accurate output.

### 7. Final Review
Diff inspected line by line; commit messages match the exact files changed; PR description includes only verified test results and accurate disclosure.
