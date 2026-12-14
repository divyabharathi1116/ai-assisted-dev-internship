# My Explanation of `calc.py`

> **Source Code Studied:** [`calc.py`](calc.py) from [programiz/Calculator](https://github.com/programiz/Calculator) (originally authored by Soyuj Jung Basnet / Programiz).

---

## 1. Introduction

For this task, I studied an open-source Python calculator program named [`calc.py`](calc.py). Instead of a simple command-line calculator that asks for numbers in the terminal using `input()`, this project builds a real desktop window with clickable buttons using Python's built-in `tkinter` module.

My goal was to read the original source code, understand how each part connects together, trace how a calculation flows from button press to answer, and be ready to explain it clearly in my own words to my mentor.

---

## 2. Purpose of the Calculator

The program creates a clean, phone-style desktop calculator window (`375x667` pixels) that lets a user:
- Enter numbers (`0`–`9`) and decimals (`.`) using either the mouse or keyboard.
- Perform basic math operations: addition (`+`), subtraction (`-`), multiplication (`×`), and division (`÷`).
- Calculate a square (`x²`) or square root (`√x`) of the current number.
- Clear the screen (`C`) or compute the final answer (`=` or the `Enter` key).

---

## 3. Important Code Sections (In My Own Words)

### A. Visual Settings at the Top (Lines 1–12)
Before the `Calculator` class starts, the code sets up reusable font styles (like `LARGE_FONT_STYLE` and `DIGITS_FONT_STYLE`) and hex color names (like `OFF_WHITE` and `LIGHT_BLUE`). Putting these at the top keeps the design consistent and makes colors or text sizes easy to change later.

### B. Setting Up the Window and Memory (`__init__`, Lines 15–45)
Inside `class Calculator:`, `__init__` sets up everything when the app starts:
- Creates the main window (`self.window = tk.Tk()`), fixes its size (`375x667`), locks resizing (`resizable(0, 0)`), and names it `"Calculator"`.
- Creates two empty text variables to remember what the user is typing:
  - `self.total_expression` (top line: older numbers and operators, e.g., `"7+5*"`)
  - `self.current_expression` (bottom line: the number currently being typed or the answer)
- Uses two dictionaries so buttons can be built in loops instead of writing separate code for every single button:
  - `self.digits` stores each digit/dot and its `(row, column)` spot on the grid.
  - `self.operations` maps Python symbols (`"/"`, `"*"`) to pretty math symbols (`"÷"`, `"×"`).

### C. Building the Screen and Buttons (Lines 54–150)
The window is split into two `tk.Frame` containers stacked vertically:
1. **Top Frame (`display_frame`):** Holds two right-aligned labels (`total_label` on top in small font, `label` below in big bold font).
2. **Bottom Frame (`buttons_frame`):** Holds a 5x4 grid (rows `0`–`4`, columns `1`–`4`) where `rowconfigure` and `columnconfigure` with `weight=1` make all buttons stretch evenly to fill the space.

### D. Handling Math and Updating the Screen (Lines 76–160)
- **Typing a digit or `.` (`add_to_expression`):** Adds the character to `self.current_expression` and updates the big bottom label.
- **Pressing `+`, `-`, `*`, `/` (`append_operator`):** Attaches the operator to `self.current_expression`, moves that piece into `self.total_expression`, clears `self.current_expression` for the next number, and updates both labels.
- **Pressing `x²` or `√x` (`square`, `sqrt`):** Immediately calculates `**2` or `**0.5` on `self.current_expression` using Python's `eval()` and updates the big label.
- **Pressing `=` or `Enter` (`evaluate`):** Joins the last typed number onto `self.total_expression` and asks Python's `eval()` to solve the math string inside a `try/except/finally` block. If valid, the answer replaces `self.current_expression` and `self.total_expression` resets to `""`. If something goes wrong (like dividing by `0`), the display shows `"Error"`.
- **Keyboard support (`bind_keys`):** Connects keyboard number keys, `.`, `+`, `-`, `*`, `/`, and `<Return>` so you don't have to click with a mouse.

---

## 4. How the Program Works Step by Step

1. Python checks `if __name__ == "__main__":` at the bottom of the file, creates one `Calculator` object, and calls `calc.run()`.
2. `__init__()` builds the window, creates the two display labels, draws the digit/operator/special buttons in a grid, and connects keyboard shortcuts.
3. `self.window.mainloop()` starts listening for user events (clicks and key presses).
4. Whenever I click `7`, `+`, `5`, `=`:
   - Clicking `7` sets `current_expression = "7"` -> bottom display shows `7`.
   - Clicking `+` moves `"7+"` into `total_expression` and resets `current_expression = ""` -> top display shows `7 + `, bottom display is blank.
   - Clicking `5` sets `current_expression = "5"` -> bottom display shows `5`.
   - Clicking `=` appends `"5"` to `total_expression` (`"7+5"`), updates top display to `7 + 5`, runs `eval("7+5")` -> `12`, clears `total_expression`, and displays `12` on the bottom label.
5. The app keeps waiting for the next button click until I close the window.

---

## 5. What I Understood

- Why two separate strings (`total_expression` and `current_expression`) are used: one tracks the full math expression being built, while the other tracks only the active number or final answer.
- Why `self.operations` stores `"/"` -> `"\u00F7"` and `"*"` -> `"\u00D7"`: Python's `eval()` only understands `/` and `*`, while users expect to see `÷` and `×` on a calculator.
- How `lambda x=digit: ...` inside a loop prevents every button from using the final loop value (each lambda captures its own button's value at creation time).
- Why `update_label()` uses `self.current_expression[:11]`: it stops very long numbers (like `1/3 = 0.3333333333333333`) from spilling off the fixed-width display.

---

## 6. What I Learned

- **GUI Event Loops:** Unlike terminal scripts that run top-to-bottom and exit, `tkinter` apps wait inside `mainloop()` and react whenever the user clicks a button or presses a key.
- **Dictionaries for UI Layouts:** Storing button coordinates in `self.digits` makes grid placement clean and avoids writing 11 duplicate `tk.Button(...)` blocks.
- **Error Handling with `try / except / finally`:** Catching errors in `evaluate()` prevents the entire calculator window from crashing when a user divides by zero.
- **Limitations of `eval()`:** Using `eval()` makes expression evaluation very short (`1` line), but it also means `square()` and `sqrt()` crash in the background if clicked when the display is empty, and `eval()` should not be used with untrusted user input in larger apps.

---

## 7. Content I Should Review and Confirm Myself

Before presenting this to my mentor, I should open [`calc.py`](calc.py) and manually verify these exact details:

- [ ] **Check line 113 & line 122 (`square` and `sqrt`):** Confirm what happens if I click `x²` or `√x` when the bottom display is empty (`""`) or showing `"Error"` — notice these two methods do **not** have a `try/except` block like `evaluate()` does!
- [ ] **Check line 137–138 (`evaluate` error behavior):** Notice that when an error happens (like `1 / 0`), `self.current_expression` becomes `"Error"`, **but `self.total_expression` is not cleared** unless I press `C`. I should test `1 / 0 =` in the app to see what stays on the top label.
- [ ] **Check line 46–52 (`bind_keys`):** Confirm which keyboard keys actually work (`0`–`9`, `.`, `+`, `-`, `*`, `/`, `Enter`) and confirm that `C`, `Backspace`, `=`, and `Escape` are **not** bound in code.
- [ ] **Check line 159 (`[:11]` slice):** Test a calculation with a long decimal like `1 / 3 =` and count how many characters appear on the bottom display.
- [ ] **Check line 37–40 (grid layout):** Confirm why `rowconfigure` starts at `0` while `columnconfigure` only runs for `1..4` (hint: row `0` has `C`, `x²`, `√x`, `÷`, while columns start at `1` instead of `0`).

