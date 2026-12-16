# Design Decisions – Task 33

## Decision 1: Mask Guardian Contact Numbers at Import Time vs Storing Raw Phone Numbers
- **Choice:** Immediately mask imported phone numbers to `XXXXXX` + last 4 digits inside `mask_contact()`.
- **Alternative:** Store full unencrypted 10-digit parent mobile numbers inside SQLite.
- **Trade-off:** Minimises breach exposure for minors' family records during development and exports, while real SMS dispatch later would require an explicit secure PII store approved after legal review.

## Decision 2: Dual Basic-Phone SMS & Printable Slip Output vs Smartphone-Only Portal
- **Choice:** Every fee account generates both a mock UPI URI and an offline-friendly SMS/print slip.
- **Alternative:** Assume every parent installs an app or scans QR codes online.
- **Trade-off:** Slightly extra notice formatting logic in `notification_service.py`, in exchange for zero digital exclusion of non-smartphone families.
