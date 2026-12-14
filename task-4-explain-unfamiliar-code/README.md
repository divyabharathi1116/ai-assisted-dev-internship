Understand how an unfamiliar open-source Python Tkinter calculator works through AI-assisted explanations, personal study notes, a source-accurate flowchart, and an AI accuracy review.

# Task 4 – Explain Unfamiliar Code (`programiz/Calculator`)

## Project Objective

The objective of this internship project is to read, run, and thoroughly explain an unfamiliar open-source Python program ([`calc.py`](calc.py)) in simple English, map its execution with a flowchart, and audit an AI explanation against the real source code to identify any missing details or assumptions.

---

## Original Source Attribution & License

- **Original Repository:** [https://github.com/programiz/Calculator](https://github.com/programiz/Calculator)
- **Original Author:** Soyuj Jung Basnet (Programiz — *Python Project-based Learning for Beginners*)
- **Attribution Note:** I did **not** create the original calculator code. [`calc.py`](calc.py) is preserved completely unchanged from the original repository.
- **License Information:** Inspection of the `programiz/Calculator` repository shows **no explicit `LICENSE` file** in the repository root (the repository contains only `.gitignore`, `README.md`, `calc.py`, and `calculator.png`). The code is publicly published by Programiz for educational learning alongside their tutorial video.

---

## Project Description

[`calc.py`](calc.py) is a 167-line Python desktop calculator built with `tkinter` (Python's built-in GUI toolkit). It opens a fixed `375x667` window featuring a two-line display (top expression history + bottom active input/result) and a button grid supporting digits (`0`–`9`), decimals (`.`), arithmetic (`+`, `-`, `×`, `÷`), clear (`C`), square (`x²`), square root (`√x`), equals (`=`), and keyboard shortcuts for digits, `.`, basic operators, and `Enter` (`<Return>`).

---

## Files Included

| File | Description |
| :--- | :--- |
| [`calc.py`](calc.py) | Unchanged original open-source Python Tkinter calculator code from `programiz/Calculator`. |
| [`README.md`](README.md) | Project overview, attribution, license details, instructions to run, and summary of findings. |
| [`AI_EXPLANATION.md`](AI_EXPLANATION.md) | Beginner-friendly AI explanation covering purpose, methods, variables, loops, conditions, I/O, and program flow. |
| [`MY_EXPLANATION.md`](MY_EXPLANATION.md) | Personal explanation written in simple English for mentor review, including a self-verification checklist. |
| [`FLOWCHART.md`](FLOWCHART.md) | Mermaid flowchart matching the exact execution flow and branches in `calc.py`. |
| [`AI_REVIEW.md`](AI_REVIEW.md) | Line-by-line accuracy review comparing `AI_EXPLANATION.md` against `calc.py`. |

---

## How I Studied the Code

1. **Cloned and inspected the original repository** to obtain [`calc.py`](calc.py) unchanged and check its author commit history and license status.
2. **Read all 167 lines of [`calc.py`](calc.py)** from top to bottom—starting with the visual constants, then `Calculator.__init__`, UI builders, event bindings, calculation methods, and the `__main__` entry point.
3. **Generated a beginner-friendly breakdown** in [`AI_EXPLANATION.md`](AI_EXPLANATION.md).
4. **Rewrote the concepts in my own words** in [`MY_EXPLANATION.md`](MY_EXPLANATION.md) with questions to double-check before meeting my mentor.
5. **Mapped every control path** into [`FLOWCHART.md`](FLOWCHART.md) without adding any features that do not exist in the code.
6. **Verified behavior with Python 3.15.2** (compiling, launching the GUI, and testing normal calculations and edge cases) and recorded the audit in [`AI_REVIEW.md`](AI_REVIEW.md).

---

## How to Run It

`calc.py` only uses Python's built-in **`tkinter`** standard library—no external `pip` packages are needed.

### Prerequisites
- Python 3 installed with `tkinter` support (verified locally on Windows with **Python 3.15.2**).

### Run Command
From the project folder, run:

```bash
python calc.py
```

*(If `python` is not on your PATH on Windows, run it with your Python interpreter path, for example `"C:\Users\<username>\AppData\Local\Programs\Python\Python315\python.exe" calc.py`.)*

---

## Flowchart Reference

See [`FLOWCHART.md`](FLOWCHART.md) for the full Mermaid diagram showing startup (`__main__`), `mainloop()` event handling, digit/operator input, `clear()`, `square()`, `sqrt()`, `evaluate()` (`try/except/finally`), display updates, and window exit.

---

## What I Learned

- How an object-oriented `tkinter` GUI structures state (`self.total_expression`, `self.current_expression`) and runs inside an event loop (`self.window.mainloop()`).
- How dictionaries (`self.digits`, `self.operations`) and loops reduce repetitive UI button code, and why `lambda x=digit:` default arguments prevent loop-closure bugs.
- How `try/except/finally` handles division-by-zero errors gracefully in `evaluate()`, and why missing `try/except` in `square()`/`sqrt()` or un-cleared `total_expression` on error are important edge cases to catch when reviewing code and AI explanations.

