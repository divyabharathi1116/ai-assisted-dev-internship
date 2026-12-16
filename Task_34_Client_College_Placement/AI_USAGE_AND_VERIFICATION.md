# AI Usage & Verification – Task 34

## AI Assistance
- Assisted in designing database tables, Flask form routes, and unit test skeletons.

## Manual Verification
- Audited `problem.md` and `proposal.md` to ensure **zero invented placement salaries or INR loss figures** (documented clear hours/cost formulas).
- Tested both unit-level (`PermissionError`) and HTTP-level (`403`) guards proving a student actor cannot self-verify CGPA/backlogs.
- Tested explainable shortlist reasons and verified no protected attributes (gender, age, caste, income, address) appear anywhere in code or schema.
- Executed `pytest` (`3 passed in 0.37s`).
