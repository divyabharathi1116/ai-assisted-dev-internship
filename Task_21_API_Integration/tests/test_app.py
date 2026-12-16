"""Flask route tests using mocked weather service responses."""

from unittest.mock import patch

from app import app
from weather_service import InvalidCityError, WeatherServiceError


def test_home_page_renders():
    client = app.test_client()
    res = client.get("/")
    assert res.status_code == 200
    assert b"Weather Information Dashboard" in res.data


def test_weather_api_empty_city():
    client = app.test_client()
    res = client.get("/api/weather?city=%20%20")
    assert res.status_code == 400
    assert "enter a city name" in res.get_json()["error"].lower()


def test_weather_api_valid_city():
    client = app.test_client()
    mock_payload = {
        "city": "Chennai",
        "country": "India",
        "latitude": 13.08,
        "longitude": 80.27,
        "temperature": 31.2,
        "temperature_unit": "°C",
        "humidity": 70,
        "humidity_unit": "%",
        "wind_speed": 14.0,
        "wind_speed_unit": "km/h",
        "weather_code": 1,
        "description": "Mainly clear",
    }
    with patch("app.get_weather_for_city", return_value=mock_payload):
        res = client.get("/api/weather?city=Chennai")
    assert res.status_code == 200
    assert res.get_json()["city"] == "Chennai"


def test_weather_api_invalid_city_returns_404():
    client = app.test_client()
    with patch("app.get_weather_for_city", side_effect=InvalidCityError("Could not find city.")):
        res = client.get("/api/weather?city=NoSuchCity")
    assert res.status_code == 404


def test_weather_api_unavailable_returns_503():
    client = app.test_client()
    with patch("app.get_weather_for_city", side_effect=WeatherServiceError("Service unavailable.")):
        res = client.get("/api/weather?city=London")
    assert res.status_code == 503
