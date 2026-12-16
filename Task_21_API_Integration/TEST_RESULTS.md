# Test Results – Weather Information Dashboard

Command executed in PowerShell:
```powershell
$env:PYTHONPATH="."; py -B -m pytest -v -p no:cacheprovider
```

**Observed Summary (Python 3.15.2, pytest 9.2.0):** `12 passed in 0.98s` (all external HTTP calls mocked; zero live internet calls required).

| Test File | Test Function | Scenario Verified | Status |
|---|---|---|---|
| `tests/test_app.py` | `test_home_page_renders` | `GET /` returns `200` and dashboard HTML | PASSED |
| `tests/test_app.py` | `test_weather_api_empty_city` | Blank `city` returns `400` | PASSED |
| `tests/test_app.py` | `test_weather_api_valid_city` | Valid mocked city returns `200` JSON | PASSED |
| `tests/test_app.py` | `test_weather_api_invalid_city_returns_404` | `InvalidCityError` returns `404` | PASSED |
| `tests/test_app.py` | `test_weather_api_unavailable_returns_503` | `WeatherServiceError` returns `503` | PASSED |
| `tests/test_weather_service.py` | `test_valid_city_returns_weather` | Geocoding + Forecast flow returns weather | PASSED |
| `tests/test_weather_service.py` | `test_empty_city_raises_without_calling_api` | Whitespace city skips API call | PASSED |
| `tests/test_weather_service.py` | `test_invalid_city_not_retried` | Empty geocoding results do not retry (`call_count == 1`) | PASSED |
| `tests/test_weather_service.py` | `test_api_timeout_retries_then_fails` | Timeout retries 3 times with backoff `[0.5, 1.0]` | PASSED |
| `tests/test_weather_service.py` | `test_server_error_retries_until_limit_reached` | HTTP `503` stops at 3 attempts | PASSED |
| `tests/test_weather_service.py` | `test_malformed_api_response_raises` | Missing forecast fields raise `WeatherServiceError` | PASSED |
| `tests/test_weather_service.py` | `test_retry_succeeds_after_temporary_failure` | Recovers after `ConnectionError` and HTTP `502` | PASSED |
