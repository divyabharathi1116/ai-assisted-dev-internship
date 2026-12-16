# System Design – Task 34

Inside `app/`:
- `student_service.py`: validated creation (`PENDING` default regardless of caller input), CSV bulk import, and restricted student-only self-edits (`skills`, `resume_link`).
- `verification_service.py`: staff-only academic verification (`PermissionError` for non-staff roles).
- `drive_service.py`: drive creation and per-drive `ON CONFLICT` attendance updates.
- `shortlist_service.py`: deterministic, explainable candidate evaluation (`ELIGIBLE` vs exact exclusion reasons) and CSV recruiter export.
