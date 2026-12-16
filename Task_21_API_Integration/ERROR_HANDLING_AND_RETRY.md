# Error Handling and Retry Strategy

## 1. Errors Handled
- **Empty city input (`400`):** Caught immediately in `geocode_city()` and `app.py` before calling Open-Meteo.
- **Unknown / invalid city (`404`):** Geocoding returning empty `results` raises `InvalidCityError`.
- **Connection timeout (`503`):** `requests.get(..., timeout=5.0)` prevents hanging indefinitely.
- **HTTP server / rate-limit errors (`5xx`, `429`):** Treated as transient failures eligible for retry.
- **Permanent client errors (`4xx` except `429`):** Fail immediately without wasting retries.
- **Malformed JSON or missing fields (`503`):** Validated in `_request_json_with_retries()` and `fetch_current_weather()`.

## 2. Retry Strategy
- **Maximum attempts:** `3` (`WEATHER_API_MAX_RETRIES=3`)
- **Exponential backoff:** `0.5s`, then `1.0s` between retries (`backoff_seconds * (2 ** attempt)`), so total retry delay stays bounded.
- **Why no retries on invalid city:** Retrying a misspelled or non-existent city would hammer the API unnecessarily and delay the error response to the user.
