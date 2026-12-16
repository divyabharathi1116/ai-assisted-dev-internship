# Design Decisions – Task 34

## Decision 1: Deterministic Rule Evaluation vs AI Ranking Model
- **Choice:** Strict boolean rules (`STAFF VERIFIED`, department, min CGPA, max backlogs) with printed explanations.
- **Alternative:** Ranking resumes using an LLM or ML similarity score.
- **Trade-off:** Guarantees 100% reproducible, bias-free, auditable campus shortlists with zero hallucinations, though recruiters still review resumes qualitatively after shortlisting.

## Decision 2: Server-Side Role Boundary Separation vs Shared Editable Google Sheet
- **Choice:** Separate endpoints/functions for student self-edits vs staff verification (`verification_service.py`).
- **Alternative:** Letting students fill master columns inside a single shared spreadsheet.
- **Trade-off:** Requires initial staff verification pass across 900 students before Drive 1, but permanently prevents unverified CGPA edits from slipping into company shortlists.
