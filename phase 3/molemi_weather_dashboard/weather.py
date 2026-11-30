"""Weather data model and Open-Meteo API client.

Open-Meteo is free and needs no API key:
  - Geocoding: turns a city name into latitude/longitude.
  - Forecast:  returns current conditions and a daily forecast.
"""

from dataclasses import dataclass, field

import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
TIMEOUT_SECONDS = 10

# WMO weather codes used by Open-Meteo -> (description, Flet icon name)
WEATHER_CODES = {
    0: ("Clear sky", "WB_SUNNY"),
    1: ("Mainly clear", "WB_SUNNY"),
    2: ("Partly cloudy", "WB_CLOUDY"),
    3: ("Overcast", "CLOUD"),
    45: ("Fog", "FOGGY"),
    48: ("Freezing fog", "FOGGY"),
    51: ("Light drizzle", "GRAIN"),
    53: ("Drizzle", "GRAIN"),
    55: ("Heavy drizzle", "GRAIN"),
    56: ("Freezing drizzle", "GRAIN"),
    57: ("Freezing drizzle", "GRAIN"),
    61: ("Light rain", "WATER_DROP"),
    63: ("Rain", "WATER_DROP"),
    65: ("Heavy rain", "WATER_DROP"),
    66: ("Freezing rain", "WATER_DROP"),
    67: ("Freezing rain", "WATER_DROP"),
    71: ("Light snow", "AC_UNIT"),
    73: ("Snow", "AC_UNIT"),
    75: ("Heavy snow", "AC_UNIT"),
    77: ("Snow grains", "AC_UNIT"),
    80: ("Light showers", "WATER_DROP"),
    81: ("Showers", "WATER_DROP"),
    82: ("Violent showers", "WATER_DROP"),
    85: ("Snow showers", "AC_UNIT"),
    86: ("Heavy snow showers", "AC_UNIT"),
    95: ("Thunderstorm", "THUNDERSTORM"),
    96: ("Thunderstorm with hail", "THUNDERSTORM"),
    99: ("Thunderstorm with hail", "THUNDERSTORM"),
}


def describe_code(code):
    """Return (description, icon name) for a WMO weather code."""
    return WEATHER_CODES.get(code, ("Unknown", "HELP_OUTLINE"))


class WeatherError(Exception):
    """Raised with a user-friendly message when weather data can't be loaded."""


class City:
    """A place the user can look up and save."""

    def __init__(self, name, country, latitude, longitude):
        self.name = name
        self.country = country
        self.latitude = latitude
        self.longitude = longitude

    @property
    def label(self):
        return f"{self.name}, {self.country}" if self.country else self.name

    def to_dict(self):
        return {
            "name": self.name,
            "country": self.country,
            "latitude": self.latitude,
            "longitude": self.longitude,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data.get("country", ""), data["latitude"], data["longitude"])

    def __eq__(self, other):
        return (
            isinstance(other, City)
            and self.name == other.name
            and round(self.latitude, 2) == round(other.latitude, 2)
            and round(self.longitude, 2) == round(other.longitude, 2)
        )

    def __repr__(self):
        return f"City({self.label!r})"


@dataclass
class DayForecast:
    date: str
    code: int
    temp_max: float
    temp_min: float

    @property
    def description(self):
        return describe_code(self.code)[0]


@dataclass
class WeatherReport:
    city: City
    temperature: float
    feels_like: float
    humidity: int
    wind_speed: float
    code: int
    time: str
    daily: list = field(default_factory=list)

    @property
    def description(self):
        return describe_code(self.code)[0]

    @property
    def icon(self):
        return describe_code(self.code)[1]


def _get_json(url, params):
    """GET a URL and return parsed JSON, turning network problems into WeatherError."""
    try:
        response = requests.get(url, params=params, timeout=TIMEOUT_SECONDS)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.ConnectionError:
        raise WeatherError("No internet connection. Check your network and tap Refresh.")
    except requests.exceptions.Timeout:
        raise WeatherError("The weather service took too long to answer. Please try again.")
    except requests.exceptions.HTTPError as e:
        raise WeatherError(f"The weather service returned an error ({e.response.status_code}).")
    except (requests.exceptions.RequestException, ValueError):
        raise WeatherError("Something went wrong while loading weather data.")


def search_city(name):
    """Look up a city by name and return the best match as a City."""
    name = name.strip()
    if not name:
        raise WeatherError("Please type a city name.")
    data = _get_json(GEOCODING_URL, {"name": name, "count": 1, "format": "json"})
    results = data.get("results") or []
    if not results:
        raise WeatherError(f"Couldn't find a city called '{name}'.")
    r = results[0]
    return City(r["name"], r.get("country", ""), r["latitude"], r["longitude"])


def parse_forecast(city, data):
    """Turn an Open-Meteo forecast JSON response into a WeatherReport."""
    try:
        current = data["current"]
        daily = data.get("daily", {})
        days = [
            DayForecast(date, code, hi, lo)
            for date, code, hi, lo in zip(
                daily.get("time", []),
                daily.get("weather_code", []),
                daily.get("temperature_2m_max", []),
                daily.get("temperature_2m_min", []),
            )
        ]
        return WeatherReport(
            city=city,
            temperature=current["temperature_2m"],
            feels_like=current["apparent_temperature"],
            humidity=current["relative_humidity_2m"],
            wind_speed=current["wind_speed_10m"],
            code=current["weather_code"],
            time=current["time"],
            daily=days,
        )
    except (KeyError, TypeError):
        raise WeatherError("The weather service sent data in an unexpected format.")


def get_weather(city):
    """Fetch current conditions and a 5-day forecast for a City."""
    params = {
        "latitude": city.latitude,
        "longitude": city.longitude,
        "current": "temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m",
        "daily": "weather_code,temperature_2m_max,temperature_2m_min",
        "timezone": "auto",
        "forecast_days": 5,
    }
    return parse_forecast(city, _get_json(FORECAST_URL, params))
