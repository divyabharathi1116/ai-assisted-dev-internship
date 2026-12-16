# What I Learned – Learning FastAPI Fast with AI

1. **AI accelerates onboarding, official docs ensure accuracy:** Using AI as a tutor got a working FastAPI API up fast, while checking `fastapi.tiangolo.com` and `docs.python.org/3` caught Windows PowerShell `Activate.ps1` differences, `httpx` requirements for `TestClient`, and whitespace string edge cases.
2. **Type hints power validation and documentation together:** Defining Pydantic models once in `models.py` automatically validates requests (`422`) and documents schemas in `/docs`.
3. **Isolated virtual environments protect global Python:** Testing `requirements.txt` inside a dedicated `.venv` confirms exact dependencies without polluting the system Python install.
