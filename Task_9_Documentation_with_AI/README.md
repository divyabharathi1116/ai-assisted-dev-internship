Done: Built a Python Student Grade Calculator with AI-assisted README, docstrings and API documentation, and verified its setup instructions.

# Student Grade Calculator

## Project Overview
A beginner-friendly Python command-line application that collects a student's name and marks for five subjects, validates every input, calculates total and average marks, and displays the final grade. Every function includes Python docstrings and matching documentation in `API_DOCUMENTATION.md`.

## Features
- Collects a non-empty student name and five subject marks (`0` to `100`).
- Rejects non-numeric values, booleans, blank inputs, and out-of-range marks with clear error messages.
- Calculates total marks (`/ 500`) and average marks (to 2 decimal places).
- Assigns letter grades: `A` (`>= 90`), `B` (`>= 75`), `C` (`>= 60`), `D` (`>= 50`), or `Fail` (`< 50`).
- Includes full function docstrings, API reference (`API_DOCUMENTATION.md`), and a documentation review (`DOCUMENTATION_REVIEW.md`).

## Project Files
- `main.py` — Student Grade Calculator source code with docstrings on all functions.
- `README.md` — Project setup, usage, sample run, and lessons learned.
- `API_DOCUMENTATION.md` — Function signatures, parameters, return values, and error types.
- `DOCUMENTATION_REVIEW.md` — Review log of AI-generated documentation checks and corrections.
- `requirements.txt` — Notes that no third-party dependencies are required.
- `screenshots/` — Folder with instructions to add a real terminal execution screenshot.

## Installation & Requirements
- **Python 3** (verified with **Python 3.15.2**)
- No external libraries are needed (standard library only).

1. Navigate to the project folder:
   ```powershell
   cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_9_Documentation_with_AI
   ```

## Execution Commands
Run the program on Windows with the Python Launcher:
```powershell
py main.py
```
*(Or on systems where `python` is mapped directly: `python main.py`.)*

## Sample Input and Output
Verified by running `py main.py` from a clean copy of this folder (testing blank name, non-numeric `"abc"`, negative `-5`, and `105` before valid marks):

```text
=== Student Grade Calculator ===
Enter student name:
Error: Student name cannot be empty.
Enter student name: Aarav
Enter marks for subject 1 (0-100): abc
Error: Invalid input. Please enter a numeric value.
Enter marks for subject 1 (0-100): -5
Error: Invalid mark. Please enter a value between 0 and 100.
Enter marks for subject 1 (0-100): 105
Error: Invalid mark. Please enter a value between 0 and 100.
Enter marks for subject 1 (0-100): 90
Enter marks for subject 2 (0-100): 85
Enter marks for subject 3 (0-100): 92
Enter marks for subject 4 (0-100): 88
Enter marks for subject 5 (0-100): 95

--- Student Grade Report ---
Student Name: Aarav
Marks: [90.0, 85.0, 92.0, 88.0, 95.0]
Total Marks: 450.00 / 500
Average Marks: 90.00
Grade: A
```

## Screenshots
See `screenshots/README.md` for step-by-step instructions to capture and save a real execution screenshot inside the `screenshots/` folder.

## What I Learned
- **Always check AI documentation against the real code:** AI can invent install steps (`pip install`), miss edge-case exceptions (`bool`, `NaN`), or misstate grade thresholds (`80` vs `75`).
- **Clean-copy testing catches setup issues:** Testing the instructions in a fresh temporary folder confirms there are no hidden dependencies or broken paths.
- **Docstrings and API docs work together:** Clear docstrings inside `main.py` make it straightforward to keep `API_DOCUMENTATION.md` accurate.
