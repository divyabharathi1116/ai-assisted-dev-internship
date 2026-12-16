# API Integration Notes – Open-Meteo

Official documentation: https://open-meteo.com/en/docs

## Two-Step API Workflow
1. **Geocoding API (`https://geocoding-api.open-meteo.com/v1/search`)**
   - Query params: `name=<city>`, `count=1`, `language=en`, `format=json`.
   - Reads `results[0]` for `name`, `country`, `latitude`, and `longitude`.
   - If `results` is empty or missing, `InvalidCityError` is raised without retrying.
2. **Forecast API (`https://api.open-meteo.com/v1/forecast`)**
   - Query params: `latitude`, `longitude`, `current=temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code`, `timezone=auto`.
   - Reads `current` and `current_units` safely, mapping `weather_code` via `WMO_WEATHER_CODES` in `weather_service.py`.

## Why Open-Meteo Was Selected
- Public weather and geocoding endpoints work without an API key for non-commercial use.
- No hardcoded secrets or keys are needed in source code; `.env.example` provides optional timeout/retry settings.
