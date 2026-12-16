This project integrates a public weather API into a Flask dashboard with error handling, retries, and automated tests.

# Weather Information Dashboard

## Project Overview
A beginner-friendly Flask web application that fetches current weather conditions for any city using the **Open-Meteo** geocoding and forecast APIs (no API key required), featuring loading feedback, friendly error messages, bounded exponential-backoff retries, and 12 mocked `pytest` tests.

## Features
- Enter and submit any city name.
- Displays current temperature, relative humidity, wind speed, and WMO weather description.
- Shows a loading spinner while weather data is being fetched.
- Returns friendly messages for empty input, unknown cities, and unavailable API responses.
- Retries transient timeouts, connection errors, and HTTP `5xx` responses without retrying permanent client errors.

## Technology Stack & API Docs
- **Python 3.15.2**, **Flask**, **Requests**, **Pytest**, HTML5, CSS3, JavaScript
- **Official API Documentation:** [https://open-meteo.com/en/docs](https://open-meteo.com/en/docs)

## Setup Instructions (Windows PowerShell)
```powershell
cd D:\INTERNSHIP\ai-assisted-dev-internship\Task_21_API_Integration
py -m pip install -r requirements.txt
```
*(Optional: copy `.env.example` to `.env` for local configuration; `.env` is ignored by `.gitignore`.)*

## Windows Run Commands
```powershell
py app.py
```
Then open `http://127.0.0.1:5000` in your browser.

## Test Commands
```powershell
$env:PYTHONPATH="."; py -m pytest -v
```
**Observed Result:** `12 passed in 0.98s`

## Error Handling & Retry Strategy
- **Input validation:** Empty city names return `400` immediately without calling the API; unknown cities return `404` without retrying.
- **Retries:** Transient `Timeout`, `ConnectionError`, `429`, and `5xx` responses retry up to 3 times with exponential backoff (`0.5s`, `1.0s`).
- **Response validation:** Incomplete JSON payloads raise `WeatherServiceError` (`503`) safely.
- Detailed notes: [ERROR_HANDLING_AND_RETRY.md](ERROR_HANDLING_AND_RETRY.md).

## Screenshot Instructions
See [screenshots/README.md](screenshots/README.md) for instructions on capturing browser and pytest screenshots.

## What I Learned
- Always separate permanent errors (invalid city) from transient errors (timeouts / `503`) when designing retry loops.
- Checking official Open-Meteo docs ensures exact field names (`temperature_2m`, `relative_humidity_2m`, `wind_speed_10m`, `weather_code`).

## What I Would Do Differently Next Time
- Add a 5-day forecast view and client-side caching for recently searched cities.

## AI Usage Disclosure
- AI assisted with scaffolding `weather_service.py`, `app.py`, frontend files, and mocked tests; Open-Meteo endpoints/fields were verified against `open-meteo.com/en/docs` and all 12 tests were executed locally with `pytest`.
