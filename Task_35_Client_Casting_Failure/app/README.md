# Pump Casting Failure & Warranty Tracker (`app/`)

## Run Locally (Windows PowerShell)
```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_35_Client_Casting_Failure\app
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
py app.py
```

## Run Automated Tests (Windows PowerShell)
```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_35_Client_Casting_Failure\app
$env:PYTHONPATH="."
py -B -m pytest -v -p no:cacheprovider
```
