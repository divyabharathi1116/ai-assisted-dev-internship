# Writing Accurate Git Commit Messages with AI

## 1. Why Accurate Commit Messages Matter
- **Easy debugging:** When a bug appears weeks later, clear commit messages help you find which change introduced it without reading every diff.
- **Faster code reviews:** Reviewers immediately understand the goal and scope of each commit.
- **Clean release history:** Meaningful messages act as a built-in changelog for your project.

---

## 2. Examples of Unclear vs. Improved Commit Messages

| Unclear Commit Message | Why It Is Unhelpful | Improved Commit Message |
|---|---|---|
| `update` | Gives zero information about what changed or why | `Add 0-100 mark validation in Student Grade Calculator` |
| `fix bug` | Does not say which file, bug, or symptom was fixed | `Fix ZeroDivisionError when averaging empty expense list` |
| `changes` | Cannot tell features apart from docs or cleanup | `Document API parameters and exceptions in API_DOCUMENTATION.md` |
| `final final code` | Describes nothing about the actual code behavior | `Add Argon2 password hashing and parameterized SQLite queries` |

---

## 3. AI-Generated Commit Messages vs. Corrected Versions

AI tools can summarize a `git diff` into commit message suggestions, but they can still exaggerate scope or miss context. Always inspect the diff before committing.

### Example A – Input Validation Change
- **AI-generated draft:**
  `Complete overhaul of Student Grade Calculator with full authentication and GUI updates`
- **Problem found during review:**
  No authentication or GUI was added; only mark validation (`0`–`100`, non-numeric check, and empty name check) was added to `main.py`.
- **Corrected commit message:**
  `Validate student name and 0-100 subject marks in grade calculator`

### Example B – Documentation Update
- **AI-generated draft:**
  `Update README and add pip requirements`
- **Problem found during review:**
  The draft implied third-party packages were added, whereas `requirements.txt` only states that standard library modules are used.
- **Corrected commit message:**
  `Add README setup guide and API docs for Student Grade Calculator`

### Example C – Unit Tests
- **AI-generated draft:**
  `Add tests`
- **Problem found during review:**
  Too vague—does not explain what was tested.
- **Corrected commit message:**
  `Add unit tests covering empty lists, negative marks, and valid averages`
