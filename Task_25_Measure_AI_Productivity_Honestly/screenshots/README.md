# Screenshots – AI Productivity Experiment

Save real screenshots after completing your manual implementation and running both test suites.

## How to Capture Real Screenshots
1. Implement `manual_version/grade_calculator.py` without AI.
2. Run both test suites from `Task_25_Measure_AI_Productivity_Honestly`:
   ```powershell
   $env:PYTHONPATH="."; py -m pytest tests/test_manual.py tests/test_ai.py -v
   ```
3. Capture the terminal output and your completed `MEASUREMENT_TEMPLATE.csv` / `MANUAL_WORK_LOG.md` using `Win + Shift + S` and save them here.
