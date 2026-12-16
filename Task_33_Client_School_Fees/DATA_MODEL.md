# Data Model – School Fee Tracker

1. **`fee_accounts`**: `id`, `admission_no` (unique), `student_name`, `class_section`, `guardian_contact_masked` (always masked `XXXXXX1234`), `term_label`, `amount_due_inr`, `due_date`, `status` (`UNPAID`/`OVERDUE`/`PAID`), `updated_at`.
2. **`receipts`**: `id`, `receipt_no` (unique), `account_id` (FK), `amount_paid_inr`, `payment_mode`, `simulated_upi_ref`, `issued_at`.
3. **`parent_notices`**: `id`, `account_id` (FK), `channel`, `notice_text`, `created_at`.
