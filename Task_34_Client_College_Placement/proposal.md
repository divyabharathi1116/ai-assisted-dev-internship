# Client Delivery Proposal – Campus Placement & Shortlisting Portal

## Target Outcome
Unify all 900 student records and placement drives in a single database so verified shortlists generate cleanly in **`< 10 minutes`**.

## 4-Week Implementation Plan
| Week | Deliverable | Acceptance Output |
| --- | --- | --- |
| **Week 1** | Student schema + bulk CSV import from existing 12 sheets + role boundaries | Students start `PENDING`; self-service edits restricted to skills/resume |
| **Week 2** | Staff academic verification workflow (`CGPA` & `backlogs`) | Audit trail with `verified_by`; unauthorized verification blocked (`403`) |
| **Week 3** | Drive setup + explainable shortlisting rules + CSV export | Exact `ELIGIBLE` / `NOT ELIGIBLE` explanations generated instantly |
| **Week 4** | Drive attendance logger + staff handover & pilot rehearsal | End-to-end mock placement drive timed `< 10 minutes` |

## Estimated Budget (INR – Beginner Pilot Estimate)
- Initial 4-week custom build & setup: **₹42,000** one-time
- Monthly college server / cloud VM & daily DB backup: **₹1,500 – ₹2,500 / month**

## Three Key Risks & Mitigations
1. **Student Attempts Self-Verification of Marks:** Mitigate on server side by locking CGPA/backlog/status updates exclusively inside `staff_verify_student()` (`role == 'STAFF'`) and ignoring client-submitted status fields during self-edits.
2. **Stale Department Exam Data:** Mitigate by importing official Registrar/Exam Cell CSVs per semester before placement season opens.
3. **Perceived Bias in Recruiter Shortlists:** Mitigate using explicit, auditable rules documented in `SHORTLISTING_RULES.md` without hidden AI weights or protected attributes.
