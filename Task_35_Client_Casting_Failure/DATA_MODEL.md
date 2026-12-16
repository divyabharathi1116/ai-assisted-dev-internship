# Data Model – Casting Failure & Warranty Tracker

1. **`casting_batches`**: `id`, `heat_number` (unique), `pump_model`, `pattern_code`, `pouring_date`, `supplier_grade`, `created_at`.
2. **`warranty_claims`**: `id`, `claim_code` (unique), `batch_id` (FK), `defect_zone`, `months_in_field`, `claim_cost_inr`, `inspection_status` (`OPEN`/`INSPECTED`/`CORRECTIVE_ACTION`/`CLOSED`), `suspected_factor`, `image_filename` (UUID only), `notes`, `reported_at`.
