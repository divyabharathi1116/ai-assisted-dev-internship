# AI Coding Incident Report Template

Use this template if a secret is exposed, AI generates insecure code, a licence issue occurs, or AI-assisted code causes a production bug.

- **Incident ID / Title:** *(e.g., INC-001 – Accidental key exposure or regression)*
- **Reported Date:** *(YYYY-MM-DD)*
- **Category:** `[ ] Exposed Secret  [ ] Security Vulnerability  [ ] Licence Violation  [ ] Production Bug`

## 1. Timeline
- *(HH:MM — Event detected)*
- *(HH:MM — Containment / rollback / key rotation completed)*

## 2. Impact
- *(What systems, users, or data were affected?)*

## 3. Root Cause
- *(Why did it happen? e.g., skipped review checklist, missing `.gitignore` rule, unverified AI query)*

## 4. Fix Applied
- *(Exact PR/commit, rotated credentials, or patched validation)*

## 5. Prevention
- *(Checklist update, pre-commit hook, or automated test added to prevent recurrence)*
