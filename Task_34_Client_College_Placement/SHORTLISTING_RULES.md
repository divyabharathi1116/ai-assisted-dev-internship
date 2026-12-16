# Transparent Shortlisting Rules & Fairness Policy (`SHORTLISTING_RULES.md`)

## 1. Role Separation Boundary
- **Student Role:** May edit **only** personal `skills` and `resume_link`. Attempting to submit `verification_status` or verify academic records is rejected (`PermissionError` / HTTP `403`).
- **Placement Staff Role (`STAFF`):** Exclusively authorized to update `cgpa`, `active_backlogs`, and `verification_status` (`VERIFIED` / `REJECTED` / `PENDING`), logged with `verified_by`.

## 2. Deterministic Eligibility Rules (`evaluate_student_for_drive`)
A student is marked **`ELIGIBLE`** for a drive if and only if ALL four transparent checks pass:
1. `verification_status == 'VERIFIED'` (verified by Placement Staff)
2. `department` is in `drive.allowed_departments`
3. `cgpa >= drive.min_cgpa`
4. `active_backlogs <= drive.max_backlogs`

Every excluded student receives an exact human-readable reason (for example: `NOT ELIGIBLE: Verification status is PENDING (must be STAFF VERIFIED); CGPA 6.80 < minimum 7.50`).

## 3. Excluded Protected & Irrelevant Attributes
This system explicitly excludes non-academic and protected attributes from schemas and evaluation logic: **no gender, age, caste, religion, family income, marital status, photograph, or residential address** is stored or scored.
