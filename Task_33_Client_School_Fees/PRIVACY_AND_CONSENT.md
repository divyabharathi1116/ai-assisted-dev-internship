# Privacy & Consent Safeguards (`PRIVACY_AND_CONSENT.md`)

Because this application touches **school students (minors under 18)**, strict data minimisation applies from Day 1.

## 1. Data Minimisation Rules Enforced in This Prototype
- **Stored only:** `admission_no`, display `student_name`, `class_section`, **masked guardian contact** (`XXXXXX3210`), `term_label`, `amount_due_inr`, `due_date`, and payment `status`.
- **Never collected or stored:** Full guardian phone numbers, Aadhaar/national IDs, birth dates, home addresses, medical notes, or real bank/UPI PIN details.

## 2. Mandatory Pre-Production Legal & Security Review
Before deploying with real student records (under India's Digital Personal Data Protection Act / applicable local laws):
1. Obtain written **verifiable parental/guardian consent** for digital fee reminders and SMS/UPI notifications.
2. Require formal **security and legal counsel review** covering access roles, encrypted backups, data retention timelines, and third-party payment gateway DPAs.
3. Never test third-party AI tools or public sandboxes with real student names or phone numbers.
