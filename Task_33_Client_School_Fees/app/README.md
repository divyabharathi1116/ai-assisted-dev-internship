# School Fee Collection & Parent Notice App (`app/`)

## Run Locally (Windows PowerShell)
```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_33_Client_School_Fees\app
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
py app.py
```

## Run Automated Tests (Windows PowerShell)
```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_33_Client_School_Fees\app
$env:PYTHONPATH="."
py -B -m pytest -v -p no:cacheprovider
```
