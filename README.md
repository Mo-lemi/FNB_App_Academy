# FNB App Academy 2026

My coursework from the **FNB App Academy**, run with the University of Johannesburg: Python basics,
digital literacy and entrepreneurship, and building mobile/web apps in Python with [Flet](https://flet.dev/).
I keep my practice tasks, activities and projects here to track my progress.

## Highlight: Weather Dashboard (capstone)

A Flet app that shows live weather for any city using the free Open-Meteo API. It has a 5-day forecast,
saves favourite cities to JSON, shows friendly error messages when offline, and comes with unit tests.
See [phase-3/unit-6-capstone/molemi_weather_dashboard](phase-3/unit-6-capstone/molemi_weather_dashboard/).

## Repository layout

```
FNB_App_Academy/
├── course-info/        Timetable, hackathon programme, Unit 0 error guide
├── phase-1/            Python basics: console programs, units 1-5
├── phase-2/            Digital literacy & entrepreneurship notes, modules 1-5 (PDFs only)
└── phase-3/            Python for mobile & web apps (Flet), units 1-6
    ├── course-material/          Study notes for every unit
    ├── unit-1-functions/
    ├── unit-2-oop-cat/
    ├── unit-2-zoo/
    ├── unit-2-longterm-files/
    ├── unit-3-greeting-app/
    ├── unit-4-routing/
    ├── unit-5-bookstore-api/
    ├── unit-5-mockapi-music/
    └── unit-6-capstone/
        └── molemi_weather_dashboard/
```

Every folder has its own README explaining what's inside.

| Phase | Focus | Start here |
|-------|-------|------------|
| 1 | Variables, strings, operators, conditions, loops, lists, dictionaries, functions | [phase-1](phase-1/) |
| 2 | Digital literacy, AI, entrepreneurship, work readiness (theory) | [phase-2](phase-2/) |
| 3 | Functions, OOP, files, APIs, multi-screen Flet apps, capstone | [phase-3](phase-3/) |

## Running the code

- **Phase 1 and the phase 3 console activities:** plain Python 3, for example `python phase-1/unit-5/contact_book.py`.
- **API activities (unit 5):** need `pip install requests`.
- **Flet apps (units 3, 4 and 6):** need a recent Flet. The easiest setup is the capstone's virtual environment:

  ```
  cd phase-3/unit-6-capstone/molemi_weather_dashboard
  python -m venv .venv
  .venv\Scripts\activate
  pip install -r requirements.txt
  ```

  Then run each app from its own folder, as its README says.

Virtual environments, caches and submission zips are kept out of git (see `.gitignore`).
