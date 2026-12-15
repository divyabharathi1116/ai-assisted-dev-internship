This project demonstrates how writing clear, structured coding prompts produces better, safer, and easier-to-understand Python programs than vague one-line prompts.

# Task 6 – Write Good Coding Prompts

## Objective
Show the difference between poor coding prompts and well-structured coding prompts by generating, improving, and testing three beginner-friendly Python programs: a Basic Calculator, a 5-Subject Student Grade Calculator, and a Number Guessing Game.

## Technologies Used
- **Python 3** (tested on **Python 3.15.2**)
- Python Standard Library (`random`)
- **Git & GitHub** for version control

## Poor vs. Improved Prompt Examples

### 1. Basic Calculator (`calculator.py`)
- **Poor prompt:** `"Create a calculator."`
- **Improved prompt:** `"Create a simple Python calculator that performs addition, subtraction, multiplication, and division. Accept two numbers from the user. Handle division by zero and display clear results. Use simple Python code."`

### 2. Student Grade Calculator (`student_grade_calculator.py`)
- **Poor prompt:** `"Create a student program."`
- **Improved prompt:** `"Write a Python program that accepts marks for five subjects, calculates the total and average, and displays the grade. Validate marks between 0 and 100. Use simple conditional statements and handle invalid inputs."`

### 3. Number Guessing Game (`number_guessing_game.py`)
- **Poor prompt:** `"Make a game."`
- **Improved prompt:** `"Create a beginner-friendly Python number guessing game. Generate a random number between 1 and 100. Ask the user to guess the number. Display whether the guess is too high or too low. Count the attempts and handle invalid inputs."`

See [PROMPT_COMPARISON.md](PROMPT_COMPARISON.md) for the detailed side-by-side analysis of all three examples.

## Project Files
- `calculator.py` — Interactive CLI calculator (`+`, `-`, `*`, `/`) with division-by-zero and input validation.
- `student_grade_calculator.py` — 5-subject marks validator, total/average calculator, and grade display.
- `number_guessing_game.py` — Random `1`–`100` guessing game with high/low hints and valid attempt counting.
- `PROMPT_COMPARISON.md` — Comparison of poor vs. improved prompts, AI suggestions, edits, and code explanations.
- `TESTING_REPORT.md` — Real test cases, invalid-input checks, and observed outputs from Python 3.15.2.
- `screenshots/` — Folder reserved for your real terminal execution screenshots.
- `README.md` — Project overview and usage instructions.

## How to Run Each Python Program
From inside the `task-6-write-good-coding-prompts` folder, run:

```bash
python calculator.py
```

```bash
python student_grade_calculator.py
```

```bash
python number_guessing_game.py
```

> **Windows Tip:** If `python` triggers the Microsoft Store shortcut on your PC, run the programs with the Python Launcher instead:
> `py calculator.py`, `py student_grade_calculator.py`, and `py number_guessing_game.py`.

## Screenshots of Program Execution
Real terminal screenshots have **not** been generated automatically so that no fake screenshots are included. After running each program in your terminal:
1. Capture the terminal output (for example, using `Win + Shift + S` on Windows).
2. Save your screenshots inside the `screenshots/` folder (for example: `screenshots/calculator.png`, `screenshots/student_grade_calculator.png`, and `screenshots/number_guessing_game.png`).

## What I Learned
- **Specificity improves code quality:** Naming the language (`Python`), exact operations, input constraints (`0`–`100` or `1`–`100`), and error cases prevents AI from guessing the wrong design.
- **Always validate edge cases:** Explicitly asking for invalid-input handling led to `try/except ValueError` loops, division-by-zero checks, and range validation.
- **Review and test every output:** Running each script with both valid and invalid inputs confirms the AI-generated logic works cleanly in real execution.
