import sys
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest
import requests

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from storage import CityStore  # noqa: E402
from weather import City, WeatherError, describe_code, get_weather, parse_forecast, search_city  # noqa: E402

JOBURG = City("Johannesburg", "South Africa", -26.20227, 28.04363)

SAMPLE_FORECAST = {
    "current": {
        "time": "2026-11-30T14:00",
        "temperature_2m": 27.4,
        "relative_humidity_2m": 40,
        "apparent_temperature": 28.1,
        "weather_code": 2,
        "wind_speed_10m": 12.3,
    },
    "daily": {
        "time": ["2026-11-30", "2026-12-01"],
        "weather_code": [2, 61],
        "temperature_2m_max": [29.0, 24.5],
        "temperature_2m_min": [15.2, 14.0],
    },
}


def fake_response(json_data, status=200):
    resp = MagicMock()
    resp.json.return_value = json_data
    if status >= 400:
        err = requests.exceptions.HTTPError(response=MagicMock(status_code=status))
        resp.raise_for_status.side_effect = err
    return resp


# ---------- City ----------

def test_city_round_trips_through_dict():
    assert City.from_dict(JOBURG.to_dict()) == JOBURG


def test_city_label_without_country():
    assert City("Atlantis", "", 0, 0).label == "Atlantis"


def test_cities_with_same_name_but_different_place_are_not_equal():
    assert City("Springfield", "US", 39.8, -89.6) != City("Springfield", "US", 37.2, -93.3)


# ---------- weather codes / parsing ----------

def test_describe_known_and_unknown_codes():
    assert describe_code(0) == ("Clear sky", "WB_SUNNY")
    assert describe_code(1234)[0] == "Unknown"


def test_parse_forecast_builds_report():
    report = parse_forecast(JOBURG, SAMPLE_FORECAST)
    assert report.temperature == 27.4
    assert report.description == "Partly cloudy"
    assert len(report.daily) == 2
    assert report.daily[1].description == "Light rain"


def test_parse_forecast_rejects_bad_data():
    with pytest.raises(WeatherError):
        parse_forecast(JOBURG, {"unexpected": True})


# ---------- API calls (network mocked) ----------

@patch("weather.requests.get")
def test_search_city_returns_first_match(mock_get):
    mock_get.return_value = fake_response(
        {"results": [{"name": "Durban", "country": "South Africa", "latitude": -29.86, "longitude": 31.03}]}
    )
    city = search_city("  durban ")
    assert city.label == "Durban, South Africa"
    assert mock_get.call_args.kwargs["params"]["name"] == "durban"


@patch("weather.requests.get")
def test_search_city_not_found(mock_get):
    mock_get.return_value = fake_response({})
    with pytest.raises(WeatherError, match="Couldn't find"):
        search_city("Nowhereville")


def test_search_city_empty_name_does_not_call_api():
    with patch("weather.requests.get") as mock_get:
        with pytest.raises(WeatherError, match="type a city"):
            search_city("   ")
        mock_get.assert_not_called()


@patch("weather.requests.get", side_effect=requests.exceptions.ConnectionError)
def test_no_internet_gives_friendly_message(mock_get):
    with pytest.raises(WeatherError, match="No internet"):
        get_weather(JOBURG)


@patch("weather.requests.get", side_effect=requests.exceptions.Timeout)
def test_timeout_gives_friendly_message(mock_get):
    with pytest.raises(WeatherError, match="too long"):
        get_weather(JOBURG)


@patch("weather.requests.get")
def test_server_error_gives_friendly_message(mock_get):
    mock_get.return_value = fake_response({}, status=503)
    with pytest.raises(WeatherError, match="503"):
        get_weather(JOBURG)


@patch("weather.requests.get")
def test_get_weather_success(mock_get):
    mock_get.return_value = fake_response(SAMPLE_FORECAST)
    report = get_weather(JOBURG)
    assert report.city == JOBURG
    assert mock_get.call_args.kwargs["params"]["forecast_days"] == 5


# ---------- storage ----------

def test_store_add_save_and_reload(tmp_path):
    path = tmp_path / "cities.json"
    store = CityStore(path)
    assert store.add(JOBURG) is True
    assert store.add(JOBURG) is False  # no duplicates
    assert CityStore(path).cities == [JOBURG]


def test_store_remove(tmp_path):
    path = tmp_path / "cities.json"
    store = CityStore(path)
    store.add(JOBURG)
    store.remove(JOBURG)
    assert CityStore(path).cities == []


def test_store_missing_file_is_empty(tmp_path):
    assert CityStore(tmp_path / "nope.json").cities == []


def test_store_damaged_file_is_empty(tmp_path):
    path = tmp_path / "cities.json"
    path.write_text("{not valid json")
    assert CityStore(path).cities == []
