# System Design – Task 35

Inside `app/`:
- `database.py`: creates `casting_batches` and `warranty_claims` with foreign-key enforcement.
- `claim_service.py`: registers heat batches, creates warranty claims, enforces magic-byte/size/extension image upload security (`validate_and_save_claim_image()`), filters by defect zone/status, and records QA inspection notes.
- `report_service.py`: computes total claims, total logged INR cost, `Outlet Flange` cluster (`8.0–10.0` months), and `pattern_code` breakdown.
