This experiment compares manual Python development against AI-assisted development for a Student Grade Calculator.
Both versions follow identical requirements and are evaluated using the exact same shared pytest test suite without fabricated metrics.

# AI vs Manual Development Experiment

## Project Overview
A controlled, honest productivity experiment comparing **Version A (`manual_version/grade_calculator.py`)** and **Version B (`ai_version/grade_calculator.py`)**. To keep the experiment genuinely fair, Version A is provided as a clean starter template for you to implement manually without AI assistance, while Version B is complete and verified against all 13 shared test cases.

## Experiment Method
- **Shared spec:** [requirements.md](requirements.md)
- **Shared tests:** `tests/shared_test_cases.json` (`13` cases: valid, zero, max, decimal, 5 grade boundaries, empty, negative, `>100`, non-numeric)
- **Fairness rules:** [EXPERIMENT_METHOD.md](EXPERIMENT_METHOD.md)

## How to Run Both Versions (Windows PowerShell)
```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_25_Measure_AI_Productivity_Honestly
$env:PYTHONPATH="."
py ai_version/grade_calculator.py
py manual_version/grade_calculator.py
```

## How to Run Tests
```powershell
$env:PYTHONPATH="."; py -m pytest tests/test_ai.py -v
$env:PYTHONPATH="."; py -m pytest tests/test_manual.py -v
```

## How to Record Measurements & Current Results Status
- **Version B (`tests/test_ai.py`):** **13 / 13 PASSED** (`0.04s` on Python 3.15.2)
- **Version A (`tests/test_manual.py`):** **0 / 13 passed** (`NotImplementedError` — pending your independent manual implementation).
- **Results Status:** **Pending manual data collection.** Record your real start/end/active time in [MANUAL_WORK_LOG.md](MANUAL_WORK_LOG.md) and [MEASUREMENT_TEMPLATE.csv](MEASUREMENT_TEMPLATE.csv), then update [FINAL_PRODUCTIVITY_REPORT.md](FINAL_PRODUCTIVITY_REPORT.md).

## Screenshot Instructions
See [screenshots/README.md](screenshots/README.md).

## What I Learned
- Honest productivity measurement requires identical test criteria, clear separation of active vs. elapsed time, and zero invented numbers.

## What I Would Improve Next Time
- Run the experiment across multiple medium-sized tasks so both learning effects and debugging time are captured accurately.

## AI Usage Disclosure
- AI generated `ai_version/grade_calculator.py`, `tests/shared_test_cases.json`, test runners, and documentation templates. `manual_version/grade_calculator.py` was deliberately left as an unimplemented starter template so you can complete Version A independently without AI.
