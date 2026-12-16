"""Open-Meteo API client with input validation, timeouts, and bounded retries."""

import os
import time
import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

WMO_WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snow fall",
    73: "Moderate snow fall",
    75: "Heavy snow fall",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail",
}


class InvalidCityError(ValueError):
    """Raised when the city input is empty or cannot be found."""


class WeatherServiceError(Exception):
    """Raised when the weather API fails, times out, or returns malformed data."""


def describe_weather_code(code):
    """Return a human-readable weather description for a WMO weather code."""
    return WMO_WEATHER_CODES.get(code, f"Weather code {code}")


def _request_json_with_retries(
    url,
    params,
    timeout=5.0,
    max_retries=3,
    backoff_seconds=0.5,
    session=None,
    sleep_fn=time.sleep,
):
    """Send a GET request with bounded exponential backoff retries on transient failures."""
    requester = session or requests
    last_error = None

    for attempt in range(max_retries):
        try:
            response = requester.get(url, params=params, timeout=timeout)

            # Do not retry permanent 4xx client errors (except 429 rate limiting).
            if 400 <= response.status_code < 500 and response.status_code != 429:
                raise WeatherServiceError(
                    f"Weather service rejected the request (HTTP {response.status_code})."
                )

            if response.status_code >= 500 or response.status_code == 429:
                raise requests.HTTPError(
                    f"Temporary server error (HTTP {response.status_code}).",
                    response=response,
                )

            try:
                data = response.json()
            except ValueError as exc:
                raise WeatherServiceError("Weather service returned invalid JSON data.") from exc

            if not isinstance(data, dict):
                raise WeatherServiceError("Weather service returned an unexpected response format.")
            return data

        except WeatherServiceError:
            raise
        except (requests.Timeout, requests.ConnectionError, requests.HTTPError, requests.RequestException) as exc:
            last_error = exc
            if attempt < max_retries - 1 and backoff_seconds > 0:
                sleep_fn(backoff_seconds * (2 ** attempt))

    raise WeatherServiceError(
        "Weather service is temporarily unavailable after multiple attempts. Please try again later."
    ) from last_error


def geocode_city(city_name, session=None, sleep_fn=time.sleep):
    """Resolve a city name into latitude, longitude, and display location."""
    if not isinstance(city_name, str) or not city_name.strip():
        raise InvalidCityError("Please enter a city name.")

    clean_city = city_name.strip()
    timeout = float(os.getenv("WEATHER_API_TIMEOUT", "5"))
    max_retries = int(os.getenv("WEATHER_API_MAX_RETRIES", "3"))

    data = _request_json_with_retries(
        GEOCODING_URL,
        params={"name": clean_city, "count": 1, "language": "en", "format": "json"},
        timeout=timeout,
        max_retries=max_retries,
        session=session,
        sleep_fn=sleep_fn,
    )

    results = data.get("results")
    if not isinstance(results, list) or len(results) == 0:
        raise InvalidCityError(f"Could not find weather information for '{clean_city}'.")

    top = results[0]
    if "latitude" not in top or "longitude" not in top:
        raise WeatherServiceError("Geocoding response is missing coordinates.")

    return {
        "name": top.get("name", clean_city),
        "country": top.get("country", ""),
        "latitude": top["latitude"],
        "longitude": top["longitude"],
    }


def fetch_current_weather(latitude, longitude, session=None, sleep_fn=time.sleep):
    """Fetch current weather conditions from Open-Meteo for given coordinates."""
    timeout = float(os.getenv("WEATHER_API_TIMEOUT", "5"))
    max_retries = int(os.getenv("WEATHER_API_MAX_RETRIES", "3"))

    data = _request_json_with_retries(
        FORECAST_URL,
        params={
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code",
            "timezone": "auto",
        },
        timeout=timeout,
        max_retries=max_retries,
        session=session,
        sleep_fn=sleep_fn,
    )

    current = data.get("current")
    units = data.get("current_units", {})
    required_fields = (
        "temperature_2m",
        "relative_humidity_2m",
        "wind_speed_10m",
        "weather_code",
    )
    if not isinstance(current, dict) or any(field not in current for field in required_fields):
        raise WeatherServiceError("Weather forecast response is incomplete.")

    return {
        "temperature": current["temperature_2m"],
        "temperature_unit": units.get("temperature_2m", "°C"),
        "humidity": current["relative_humidity_2m"],
        "humidity_unit": units.get("relative_humidity_2m", "%"),
        "wind_speed": current["wind_speed_10m"],
        "wind_speed_unit": units.get("wind_speed_10m", "km/h"),
        "weather_code": current["weather_code"],
        "description": describe_weather_code(current["weather_code"]),
    }


def get_weather_for_city(city_name, session=None, sleep_fn=time.sleep):
    """Look up coordinates for city_name and return combined weather data."""
    location = geocode_city(city_name, session=session, sleep_fn=sleep_fn)
    weather = fetch_current_weather(
        location["latitude"],
        location["longitude"],
        session=session,
        sleep_fn=sleep_fn,
    )
    return {
        "city": location["name"],
        "country": location["country"],
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        **weather,
    }
