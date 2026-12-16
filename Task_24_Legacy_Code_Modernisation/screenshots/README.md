# Screenshots – Legacy Code Modernisation

Save real terminal screenshots of the test runs here.

## How to Capture Real Screenshots
1. Open PowerShell inside `Task_24_Legacy_Code_Modernisation`.
2. Run:
   ```powershell
   $env:PYTHONPATH="."; py -m pytest -v
   ```
3. Also run both versions side by side:
   ```powershell
   $env:PYTHONPATH="."; py legacy/marks_calculator_legacy.py; py refactored/marks_calculator.py
   ```
4. Press `Win + Shift + S` and save the images inside this `screenshots/` folder.
