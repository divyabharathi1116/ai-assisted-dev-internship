# System Design – Task 33

Inside `app/`:
- `database.py` creates normalized tables (`fee_accounts`, `receipts`, `parent_notices`) with foreign keys.
- `fee_service.py` enforces masked contact normalization (`mask_contact()`), validated CSV import, search/status filtering, KPI counts, and CSV ledger export.
- `receipt_service.py` builds demo `upi://pay?...` strings and atomically marks accounts `PAID` while inserting an instant numbered receipt.
- `notification_service.py` produces both concise basic-phone SMS text and printable paper reminder slips.
