# Unit 4: Multi-view Flet app with routing

A Flet app with several screens. Each one is its own `View`, and the app switches between them using routes.

| Route | Page |
|-------|------|
| `/` or `/home` | Home: links to Settings and Profile in the app bar |
| `/settings` | Settings page with a Back button |
| `/profile` | Profile page with a Back button |
| anything else | Error page |

## How to run

From this folder:

```
cd src
python main.py
```

Or, with the Flet CLI installed: `flet run` from this folder (it reads `pyproject.toml`, which points to `src/`).

These Flet apps use the newer Flet API (`ft.run`, `page.push_route`), so they need a recent Flet (the version in the capstone's `requirements.txt` works). Flet 0.28 is too old.

## Folders

- [src/](src/): the app code
- [tests/](tests/): Flet's integration test template

**Note:** `tests/test_main.py` is still the test that came with the Flet project template. It checks a counter
button that this app doesn't have, so it will fail until it's rewritten for these pages.

`Multi-View Apps, Forms & Styling.png` is a screenshot of the Unit 4 lesson page.
