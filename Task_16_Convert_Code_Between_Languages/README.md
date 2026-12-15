Done: Converted a Python Student Grade Calculator into JavaScript and verified both implementations using identical test cases.

# Python to JavaScript Code Conversion

## Overview
This project converts a Python **Student Grade Calculator** (`python_version.py`) into equivalent JavaScript (`javascript_version.js`) and verifies both implementations against an identical 10-case JSON test fixture (`test_cases.json`).

## Project Files
- `python_version.py` — Original Python implementation.
- `javascript_version.js` — Converted JavaScript (Node.js) implementation.
- `test_cases.json` — Shared dataset of 10 valid and invalid test cases.
- `test_python.py` — Python `unittest` runner for `test_cases.json`.
- `test_javascript.js` — Node.js `assert` runner for `test_cases.json`.
- `ORIGINAL_PYTHON_CODE.md` — Summary of the Python design.
- `CONVERSION_NOTES.md` — Python-to-JavaScript syntax and helper mapping.
- `BEHAVIOUR_COMPARISON.md` — Division, floating-point, type coercion, and rounding comparison.
- `TEST_RESULTS.md` — Side-by-side results across all 10 shared test cases.
- `AI_CONVERSION_REVIEW.md` — Conversion bugs caught and lessons learned.

## Installation & Requirements
- **Python 3** (verified on **Python 3.15.2**)
- **Node.js** (verified on **v20.18.0**)
- No third-party packages are required.

```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_16_Convert_Code_Between_Languages
```

## Execution Commands
Run the Python version:
```powershell
py python_version.py
```

Run the JavaScript version:
```powershell
node javascript_version.js
```

## Testing Instructions
Run both test suites using the shared `test_cases.json`:
```powershell
py test_python.py
node test_javascript.js
```

## What I Learned
- **Type coercion differences matter:** In JavaScript, `Number("")` evaluates to `0` instead of raising an error like Python's `float("")`, so explicit blank-string checks are essential.
- **Return types of rounding helpers differ:** Python's `round()` returns a `float`, whereas JS `.toFixed(2)` returns a `string` unless converted back with `Number(...)`.
- **Shared JSON test cases guarantee parity:** Running both languages against the exact same `test_cases.json` proves identical outputs and error handling.
