# Data Model – Pharmacy Expiry Tracker

1. **`stores`**: `id`, `store_code` (unique `ST-01`..`ST-05`), `store_name`, `city_area`.
2. **`batches`**: `id`, `store_id` (FK), `medicine_name`, `batch_number`, `expiry_date` (`YYYY-MM-DD`), `quantity`, `unit_cost_inr`, `cold_chain_required` (`0`/`1`), `updated_at`, `UNIQUE(store_id, medicine_name, batch_number)`.
3. **`transfers`**: `id`, `from_store_id`, `to_store_id`, `batch_id`, `quantity`, `reason`, `created_at`.
4. **`temperature_logs`**: `id`, `store_id`, `temperature_c`, `status` (`NORMAL_2_TO_8C` or `OUT_OF_RANGE_ALERT`), `recorded_at`.
