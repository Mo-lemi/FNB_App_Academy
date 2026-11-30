# Weather Dashboard

A Flet app that shows live weather for any city, using the free [Open-Meteo](https://open-meteo.com/) API (no API key needed).

FNB App Academy, Unit 6 capstone, by Molemi Molokoane.

## Features

- **Search** any city by name.
- **Current weather**: temperature, conditions, feels-like, humidity and wind.
- **5-day forecast** with icons.
- **Refresh** button that reloads live data.
- **Saved cities** screen. Bookmark a city and it is saved to `data/saved_cities.json`, so it is still there after you close the app.
- **Clear error messages** when there is no internet, the server is slow, or a city can't be found.

## How to run

You need Python 3.10 or newer. Open a terminal in this folder, then:

```
python -m venv .venv
.venv\Scripts\activate          (on macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
python main.py
```

Run the unit tests (they don't need internet):

```
python -m pytest
```

## Project structure

| File | What it does |
|------|--------------|
| `main.py` | The Flet app: theme, Weather and Saved screens, navigation |
| `weather.py` | `City` class, weather data classes, Open-Meteo API calls and error handling |
| `storage.py` | `CityStore` class that saves and loads favourite cities as JSON |
| `tests/test_weather.py` | Unit tests (network calls are mocked) |
| `data/` | Created automatically to hold `saved_cities.json` |
| `molemi_weather_dashboard.mp4` | Screen recording demo of the app |

## What it uses from the course

- **OOP**: the `City`, `WeatherReport` and `CityStore` classes.
- **Persistence**: JSON file storage for saved cities.
- **Live API**: Open-Meteo geocoding and forecast endpoints, called with `requests`.
- **Multi-view Flet UI**: routing between `/` and `/saved`, a bottom navigation bar, and one theme colour set through `page.theme`.
