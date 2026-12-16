"""Mocked unit tests for weather_service.py (no internet required)."""

from unittest.mock import Mock
import pytest
import requests

from weather_service import (
    InvalidCityError,
    WeatherServiceError,
    get_weather_for_city,
)


def make_response(status_code=200, json_data=None, json_error=False):
    resp = Mock()
    resp.status_code = status_code
    if json_error:
        resp.json.side_effect = ValueError("Invalid JSON")
    else:
        resp.json.return_value = json_data
    return resp


def test_valid_city_returns_weather():
    session = Mock()
    session.get.side_effect = [
        make_response(
            200,
            {"results": [{"name": "London", "country": "United Kingdom", "latitude": 51.5, "longitude": -0.12}]},
        ),
        make_response(
            200,
            {
                "current": {
                    "temperature_2m": 18.4,
                    "relative_humidity_2m": 65,
                    "wind_speed_10m": 12.5,
                    "weather_code": 2,
                },
                "current_units": {
                    "temperature_2m": "°C",
                    "relative_humidity_2m": "%",
                    "wind_speed_10m": "km/h",
                },
            },
        ),
    ]

    result = get_weather_for_city("London", session=session, sleep_fn=lambda _: None)
    assert result["city"] == "London"
    assert result["temperature"] == 18.4
    assert result["humidity"] == 65
    assert result["wind_speed"] == 12.5
    assert result["description"] == "Partly cloudy"
    assert session.get.call_count == 2


def test_empty_city_raises_without_calling_api():
    session = Mock()
    with pytest.raises(InvalidCityError):
        get_weather_for_city("   ", session=session, sleep_fn=lambda _: None)
    session.get.assert_not_called()


def test_invalid_city_not_retried():
    session = Mock()
    session.get.return_value = make_response(200, {"results": []})
    with pytest.raises(InvalidCityError):
        get_weather_for_city("NoSuchCityXYZ", session=session, sleep_fn=lambda _: None)
    assert session.get.call_count == 1


def test_api_timeout_retries_then_fails():
    session = Mock()
    session.get.side_effect = requests.Timeout("Timed out")
    sleep_calls = []

    with pytest.raises(WeatherServiceError):
        get_weather_for_city("London", session=session, sleep_fn=sleep_calls.append)

    assert session.get.call_count == 3
    assert sleep_calls == [0.5, 1.0]


def test_server_error_retries_until_limit_reached():
    session = Mock()
    session.get.return_value = make_response(503, {})
    with pytest.raises(WeatherServiceError):
        get_weather_for_city("London", session=session, sleep_fn=lambda _: None)
    assert session.get.call_count == 3


def test_malformed_api_response_raises():
    session = Mock()
    session.get.side_effect = [
        make_response(
            200,
            {"results": [{"name": "London", "country": "UK", "latitude": 51.5, "longitude": -0.12}]},
        ),
        make_response(200, {"current": {"temperature_2m": 18.4}}),
    ]
    with pytest.raises(WeatherServiceError):
        get_weather_for_city("London", session=session, sleep_fn=lambda _: None)


def test_retry_succeeds_after_temporary_failure():
    session = Mock()
    session.get.side_effect = [
        requests.ConnectionError("Temporary network drop"),
        make_response(
            200,
            {"results": [{"name": "Tokyo", "country": "Japan", "latitude": 35.68, "longitude": 139.69}]},
        ),
        make_response(502, {}),
        make_response(
            200,
            {
                "current": {
                    "temperature_2m": 22.0,
                    "relative_humidity_2m": 50,
                    "wind_speed_10m": 8.2,
                    "weather_code": 0,
                }
            },
        ),
    ]

    result = get_weather_for_city("Tokyo", session=session, sleep_fn=lambda _: None)
    assert result["city"] == "Tokyo"
    assert result["description"] == "Clear sky"
    assert session.get.call_count == 4
