# System Design – Task 32

Modular Flask architecture inside `app/`:
- `database.py` manages schema creation and seeds 5 fictional pharmacy branches (`ST-01`..`ST-05`).
- `csv_import.py` parses uploaded or pasted CSV rows, validates required headers/types/dates, prevents duplicates inside both the CSV payload and SQLite, and returns structured error lists.
- `expiry_service.py` computes deterministic days-to-expiry tiers (`EXPIRED`, `CRITICAL_30`, `WARNING_60`, `WATCH_90`, `SAFE`), logs `2–8 °C` readings, and formats simulated WhatsApp previews.
- `transfer_service.py` validates quantities and commits source decrement + destination upsert + transfer audit inside a single transaction.
- `report_service.py` aggregates expiry risk values, cold-chain alert counts, and transfer totals.
