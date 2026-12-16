# AI Usage Log – Task 21 (API Integration)

## How AI Assisted
- Used Open-Meteo documentation (`https://open-meteo.com/en/docs`) to confirm exact `current=` parameter names (`temperature_2m`, `relative_humidity_2m`, `wind_speed_10m`, `weather_code`).
- AI helped scaffold `weather_service.py`, Flask routes in `app.py`, frontend UI (`templates/index.html`, `static/style.css`, `static/script.js`), and mocked `pytest` tests.

## What Was Checked and Corrected
- Verified that `InvalidCityError` and `4xx` errors (except `429`) are **not** retried.
- Added validation checking `isinstance(current, dict)` and all four required forecast fields so incomplete responses fail gracefully instead of raising `KeyError`.
- Replaced `time.sleep` with an injectable `sleep_fn` parameter so retry backoff tests run instantly without waiting in real time.
