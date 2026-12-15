# Prompt Comparison – Poor vs. Improved Coding Prompts

This document compares vague ("poor") prompts against clear, structured ("improved") prompts across three beginner-friendly Python projects.

---

## Example 1 – Basic Calculator (`calculator.py`)

### Original Poor Prompt
> "Create a calculator."

### Improved Coding Prompt
> "Create a simple Python calculator that performs addition, subtraction, multiplication, and division. Accept two numbers from the user. Handle division by zero and display clear results. Use simple Python code."

### AI-Generated Suggestions
- **From the poor prompt:** A generic prompt leaves out the programming language, interface (CLI vs. GUI), supported operations, and error handling. AI may guess JavaScript/HTML or write an unsafe `eval()` one-liner without division-by-zero checks.
- **From the improved prompt:** AI suggested separate helper functions (`get_number`, `get_operator`, `calculate`), a `while True` input validation loop using `try/except ValueError`, an explicit `if num2 == 0` guard for division, and a clear formatted result (`Result: num1 operator num2 = result`).

### Differences Between the Two Prompts
| Aspect | Poor Prompt | Improved Prompt |
|---|---|---|
| Language specified | No | Yes (`Python`) |
| Operations listed | No | Yes (`+`, `-`, `*`, `/`) |
| Input format | Unclear | Two numbers from the user |
| Error handling | None mentioned | Handle division by zero |
| Code style | Unspecified | Simple Python code |

### Which Prompt Generated Better Results
The **improved prompt** generated much better, safer, and directly runnable code because every requirement (language, operations, edge cases, and style) was specified upfront.

### Changes Made to the AI-Generated Code
- Organized the logic into small functions (`get_number`, `get_operator`, `calculate`, `main`) so each piece is easy to read and test.
- Added a loop asking whether the user wants to calculate again (`yes/no`), making it easy to test multiple operations in one session.
- Added validation for unsupported operators (anything other than `+`, `-`, `*`, `/`).

### Understanding of the Final Code
`get_number()` loops until `float(user_input)` succeeds, preventing crashes on text like `"abc"`. `get_operator()` checks that the symbol is in `("+", "-", "*", "/")`. `calculate()` returns `None` when dividing by zero so `main()` can print `"Error: Division by zero is not allowed."` instead of crashing with `ZeroDivisionError`.

---

## Example 2 – Student Grade Calculator (`student_grade_calculator.py`)

### Original Poor Prompt
> "Create a student program."

### Improved Coding Prompt
> "Write a Python program that accepts marks for five subjects, calculates the total and average, and displays the grade. Validate marks between 0 and 100. Use simple conditional statements and handle invalid inputs."

### AI-Generated Suggestions
- **From the poor prompt:** "Student program" could mean anything—attendance tracker, database CRUD app, or GPA calculator—forcing unnecessary guesswork.
- **From the improved prompt:** AI suggested looping 5 times with `range(1, 6)`, validating numeric input with `try/except ValueError`, checking `0 <= mark <= 100`, computing `sum(marks)` and `total / len(marks)`, and assigning grades using `if`/`elif`/`else`.

### Differences Between the Two Prompts
| Aspect | Poor Prompt | Improved Prompt |
|---|---|---|
| Purpose | Ambiguous | Total, average, and grade for 5 subjects |
| Language | Unspecified | Python |
| Validation rules | None | Marks must be `0` to `100` + handle invalid inputs |
| Control flow hint | None | Simple conditional statements |

### Which Prompt Generated Better Results
The **improved prompt** produced the exact 5-subject grading program needed without extra complexity or missing validation.

### Changes Made to the AI-Generated Code
- Moved single-subject input validation into `get_valid_mark(subject_number)` so invalid entries only re-prompt for that specific subject instead of restarting all five subjects.
- Extracted `determine_grade(average)` into its own clean `if`/`elif`/`else` function (`A`, `B`, `C`, `D`, `Fail`).

### Understanding of the Final Code
The `for` loop calls `get_valid_mark()` five times and appends each valid `float` mark to `marks`. It rejects text (via `ValueError`) and numbers below `0` or above `100` (via `0 <= mark <= 100`). Finally, `sum(marks) / len(marks)` computes the average and `determine_grade()` maps it to a letter grade.

---

## Example 3 – Number Guessing Game (`number_guessing_game.py`)

### Original Poor Prompt
> "Make a game."

### Improved Coding Prompt
> "Create a beginner-friendly Python number guessing game. Generate a random number between 1 and 100. Ask the user to guess the number. Display whether the guess is too high or too low. Count the attempts and handle invalid inputs."

### AI-Generated Suggestions
- **From the poor prompt:** Too broad; AI does not know whether to build Tic-Tac-Toe, Snake, Hangman, or a console/GUI game.
- **From the improved prompt:** AI suggested using Python's built-in `random.randint(1, 100)`, a `while True` guessing loop, `int()` conversion inside `try/except ValueError`, range validation (`1 <= guess <= 100`), `"Too low!"` / `"Too high!"` feedback, and an `attempts` counter.

### Differences Between the Two Prompts
| Aspect | Poor Prompt | Improved Prompt |
|---|---|---|
| Game type | Unknown | Number guessing game (`1` to `100`) |
| Language & level | Unknown | Beginner-friendly Python |
| Core mechanics | Unknown | Random target, high/low hints, attempt counter |
| Error handling | None | Handle invalid inputs |

### Which Prompt Generated Better Results
The **improved prompt** immediately yielded a complete, playable, crash-free console game tailored for beginners.

### Changes Made to the AI-Generated Code
- Placed `attempts += 1` *after* both numeric (`ValueError`) and range (`1 <= guess <= 100`) checks so invalid guesses do not inflate the player's attempt count.
- Added an optional `secret_number=None` parameter to `play_game()` (defaulting to `random.randint(1, 100)`) to keep normal gameplay random while making code easy to test.

### Understanding of the Final Code
`random.randint(1, 100)` picks a secret integer once at the start. Each loop iteration validates that the user typed an integer within `1` to `100`, increments `attempts`, compares `guess` to `secret_number`, and prints `"Too low! Try again."`, `"Too high! Try again."`, or the winning message with the total attempts before returning.
