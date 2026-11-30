# tests

Unit tests for the Weather Dashboard. Run them from the app folder with `python -m pytest`.

`test_weather.py` covers the `City` class, parsing Open-Meteo responses, the friendly error messages
(no internet, timeout, server error, city not found), and saving and loading cities to JSON.
The network is mocked, so the tests don't need internet.
