# Design Decisions – Student Career Roadmap Advisor

## Decision 1: Deterministic Rule-Based Engine vs External LLM API
- **Chosen Option:** Rule-based lookup dictionary + score/budget helpers in `career_engine.py`.
- **Alternatives Considered:** Calling a hosted LLM API (OpenAI / Gemini) to generate open-ended advice on every form submission.
- **Trade-offs:**
  - *Pros:* Works 100% offline, zero API key risk or billing cost, fast deterministic responses, and easy to unit-test with exact assertions.
  - *Cons:* Static advice covers 6 deep tracks plus a cross-disciplinary template; less conversational than a generative chatbot.
- **Why Right for This Capstone:** Students need accurate, non-hallucinated exam names and clear rule-based disclaimers rather than unpredictable AI phrasing.

## Decision 2: Server-Rendered Flask Templates + SQLite vs React SPA + Separate API
- **Chosen Option:** Flask Jinja2 server-rendered templates paired with SQLite and lightweight vanilla JavaScript (`script.js`).
- **Alternatives Considered:** Separate React/Next.js frontend communicating with a Flask REST backend and PostgreSQL.
- **Trade-offs:**
  - *Pros:* Single codebase, zero npm build pipeline required to run the core app, accessible semantic HTML out of the box, easy local setup with two pip packages (`Flask`, `pytest`).
  - *Cons:* Full page reload when submitting `/advisor`; SQLite single-writer lock would need upgrading to PostgreSQL if scaled to hundreds of concurrent writes per second.
