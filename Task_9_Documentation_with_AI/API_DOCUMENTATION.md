# API Documentation – Student Grade Calculator

Module: `main.py`  
Python Version: Python 3.x (tested on Python 3.15.2)

This document describes every public function in `main.py`, including its parameters, return values, and exceptions.

---

## Functions

### `validate_mark(raw_value)`
Converts raw user or caller input into a validated floating-point mark between `0` and `100`.

- **Parameters:**
  - `raw_value` (`str | int | float`): The input mark value to validate.
- **Returns:**
  - `float`: Validated mark in the range `0.0` to `100.0`.
- **Raises:**
  - `ValueError`:
    - If `raw_value` is a `bool` (`True` or `False`).
    - If `raw_value` cannot be converted to `float` (e.g., `"abc"` or `None`).
    - If `raw_value` converts to `NaN`, `inf`, or `-inf`.
    - If the numeric mark is `< 0` or `> 100`.

---

### `get_subject_marks(subject_count=5)`
Repeatedly prompts the user in the terminal until `subject_count` valid marks are collected.

- **Parameters:**
  - `subject_count` (`int`, optional): Number of subject marks to collect. Defaults to `5`.
- **Returns:**
  - `list[float]`: List of validated marks.
- **Raises:**
  - `ValueError`: If `subject_count` is not a positive integer (or is a `bool` or `< 1`).
- **Behavior:**
  - Prints `"Error: ..."` and re-prompts on invalid input instead of crashing.

---

### `calculate_total(marks)`
Calculates the sum of all marks in a non-empty list.

- **Parameters:**
  - `marks` (`list[int | float]`): Non-empty list of valid marks (`0` to `100`).
- **Returns:**
  - `float`: Total sum of all marks.
- **Raises:**
  - `ValueError`: If `marks` is not a `list`, is empty (`[]`), or contains any invalid mark.

---

### `calculate_average(marks)`
Calculates the arithmetic mean of a non-empty list of marks.

- **Parameters:**
  - `marks` (`list[int | float]`): Non-empty list of valid marks (`0` to `100`).
- **Returns:**
  - `float`: Average mark (`total / len(marks)`).
- **Raises:**
  - `ValueError`: If `marks` is not a `list`, is empty (`[]`), or contains any invalid mark.

---

### `determine_grade(average)`
Maps a validated average mark (`0` to `100`) to a grade string.

- **Parameters:**
  - `average` (`int | float`): Average mark between `0` and `100`.
- **Returns:**
  - `str`: Grade classification:
    - `"A"` for `average >= 90`
    - `"B"` for `75 <= average < 90`
    - `"C"` for `60 <= average < 75`
    - `"D"` for `50 <= average < 60`
    - `"Fail"` for `average < 50`
- **Raises:**
  - `ValueError`: If `average` fails `validate_mark(average)`.

---

### `display_result(student_name, marks, total, average, grade)`
Prints the formatted student grade report to standard output.

- **Parameters:**
  - `student_name` (`str`): Student's name.
  - `marks` (`list[float]`): Validated subject marks.
  - `total` (`float`): Total marks.
  - `average` (`float`): Average marks.
  - `grade` (`str`): Final grade (`A`, `B`, `C`, `D`, or `Fail`).
- **Returns:**
  - `None`

---

### `main()`
Entry point for the interactive CLI application.

- **Parameters:** None.
- **Returns:** `None`
- **Behavior:**
  - Prompts for a non-empty student name, collects 5 valid subject marks, computes total, average, and grade, and displays the formatted report.
