"""Weather Dashboard - FNB App Academy Unit 6 capstone.

Search any city, see live weather from Open-Meteo, and save favourite cities.
Run with:  flet run main.py   (or: python main.py)
"""

import asyncio
from datetime import date
from pathlib import Path

import flet as ft

from storage import CityStore
from weather import City, WeatherError, describe_code, get_weather, search_city

DATA_FILE = Path(__file__).parent / "data" / "saved_cities.json"
DEFAULT_CITY = City("Johannesburg", "South Africa", -26.20227, 28.04363)
ACCENT = ft.Colors.INDIGO
GAP = 16


class AppState:
    """Everything the screens share: saved cities and the weather being shown."""

    def __init__(self):
        self.store = CityStore(DATA_FILE)
        self.city = self.store.cities[0] if self.store.cities else DEFAULT_CITY
        self.report = None
        self.error = None
        self.loading = False


def day_name(iso_date, index):
    return "Today" if index == 0 else date.fromisoformat(iso_date).strftime("%a")


def main(page: ft.Page):
    page.title = "Weather Dashboard"
    page.theme = ft.Theme(color_scheme_seed=ACCENT)
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window.width = 420
    page.window.height = 780

    state = AppState()
    search_field = ft.TextField(
        hint_text="Search a city, e.g. Durban",
        prefix_icon=ft.Icons.SEARCH,
        expand=True,
        on_submit=lambda e: page.run_task(on_search),
    )

    # ---------- actions ----------

    def show_message(text):
        page.show_dialog(ft.SnackBar(ft.Text(text)))

    async def load_weather(city):
        state.city = city
        state.loading = True
        state.error = None
        render()
        try:
            state.report = await asyncio.to_thread(get_weather, city)
        except WeatherError as e:
            state.report = None
            state.error = str(e)
        finally:
            state.loading = False
            render()

    async def on_search(e=None):
        try:
            state.loading = True
            render()
            city = await asyncio.to_thread(search_city, search_field.value or "")
        except WeatherError as e:
            state.loading = False
            render()
            show_message(str(e))
            return
        search_field.value = ""
        await load_weather(city)

    async def on_refresh(e=None):
        await load_weather(state.city)

    def on_toggle_save(e):
        if state.store.contains(state.city):
            state.store.remove(state.city)
            show_message(f"Removed {state.city.label} from saved cities")
        else:
            state.store.add(state.city)
            show_message(f"Saved {state.city.label}")
        render()

    async def open_saved_city(city):
        await page.push_route("/")
        await load_weather(city)

    def delete_saved_city(city):
        state.store.remove(city)
        show_message(f"Removed {city.label}")
        render()

    async def on_nav_change(e):
        await page.push_route("/" if e.control.selected_index == 0 else "/saved")

    # ---------- building blocks ----------

    def nav_bar(index):
        return ft.NavigationBar(
            selected_index=index,
            on_change=on_nav_change,
            destinations=[
                ft.NavigationBarDestination(icon=ft.Icons.CLOUD_OUTLINED, selected_icon=ft.Icons.CLOUD, label="Weather"),
                ft.NavigationBarDestination(icon=ft.Icons.BOOKMARK_BORDER, selected_icon=ft.Icons.BOOKMARK, label="Saved"),
            ],
        )

    def stat(icon, label, value):
        return ft.Column(
            [ft.Icon(icon, size=20), ft.Text(value, weight=ft.FontWeight.BOLD), ft.Text(label, size=12)],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=2,
        )

    def error_panel(message):
        content = ft.Column(
            [
                ft.Icon(ft.Icons.CLOUD_OFF, size=48, color=ft.Colors.ERROR),
                ft.Text("Couldn't load the weather", size=18, weight=ft.FontWeight.BOLD),
                ft.Text(message, text_align=ft.TextAlign.CENTER),
                ft.Button(content="Try again", icon=ft.Icons.REFRESH, on_click=on_refresh),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=8,
        )
        # Wrapping in a centred Row makes the card full width, matching the weather card.
        return ft.Card(
            content=ft.Container(
                padding=GAP,
                content=ft.Row([content], alignment=ft.MainAxisAlignment.CENTER),
            )
        )

    def weather_card(report):
        saved = state.store.contains(report.city)
        header = ft.Row(
            [
                ft.Column(
                    [
                        ft.Text(report.city.label, size=20, weight=ft.FontWeight.BOLD),
                        ft.Text(f"Updated {report.time.replace('T', ' ')}", size=12),
                    ],
                    spacing=0,
                    expand=True,
                ),
                ft.IconButton(
                    icon=ft.Icons.BOOKMARK if saved else ft.Icons.BOOKMARK_ADD_OUTLINED,
                    tooltip="Remove from saved" if saved else "Save city",
                    on_click=on_toggle_save,
                ),
            ]
        )
        main_reading = ft.Row(
            [
                ft.Icon(getattr(ft.Icons, report.icon), size=72, color=ft.Colors.PRIMARY),
                ft.Column(
                    [
                        ft.Text(f"{report.temperature:.0f}°C", size=44, weight=ft.FontWeight.BOLD),
                        ft.Text(report.description, size=16),
                    ],
                    spacing=0,
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=GAP,
        )
        stats = ft.Row(
            [
                stat(ft.Icons.THERMOSTAT, "Feels like", f"{report.feels_like:.0f}°C"),
                stat(ft.Icons.WATER_DROP_OUTLINED, "Humidity", f"{report.humidity}%"),
                stat(ft.Icons.AIR, "Wind", f"{report.wind_speed:.0f} km/h"),
            ],
            alignment=ft.MainAxisAlignment.SPACE_AROUND,
        )
        return ft.Card(
            content=ft.Container(padding=GAP, content=ft.Column([header, main_reading, ft.Divider(), stats], spacing=GAP))
        )

    def forecast_row(report):
        tiles = []
        for i, day in enumerate(report.daily):
            tiles.append(
                ft.Card(
                    expand=True,
                    content=ft.Container(
                        padding=8,
                        content=ft.Column(
                            [
                                ft.Text(day_name(day.date, i), weight=ft.FontWeight.BOLD),
                                ft.Icon(getattr(ft.Icons, describe_code(day.code)[1]), color=ft.Colors.PRIMARY),
                                ft.Text(f"{day.temp_max:.0f}°", weight=ft.FontWeight.BOLD),
                                ft.Text(f"{day.temp_min:.0f}°", size=12),
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=4,
                        ),
                    ),
                )
            )
        return ft.Column([ft.Text("5-day forecast", size=16, weight=ft.FontWeight.BOLD), ft.Row(tiles, spacing=4)])

    # ---------- views ----------

    def home_view():
        if state.loading:
            body = [ft.Container(ft.ProgressRing(), alignment=ft.Alignment.CENTER, padding=40)]
        elif state.error:
            body = [error_panel(state.error)]
        elif state.report:
            body = [weather_card(state.report), forecast_row(state.report)]
        else:
            body = []

        return ft.View(
            route="/",
            appbar=ft.AppBar(
                title=ft.Text("Weather Dashboard"),
                bgcolor=ft.Colors.PRIMARY_CONTAINER,
                actions=[ft.IconButton(ft.Icons.REFRESH, tooltip="Refresh", on_click=on_refresh)],
            ),
            navigation_bar=nav_bar(0),
            padding=GAP,
            spacing=GAP,
            scroll=ft.ScrollMode.AUTO,
            controls=[
                ft.Row([search_field, ft.Button(content="Search", icon=ft.Icons.SEARCH, on_click=on_search)]),
                *body,
            ],
        )

    def saved_view():
        if state.store.cities:
            items = [
                ft.Card(
                    content=ft.ListTile(
                        leading=ft.Icon(ft.Icons.LOCATION_CITY, color=ft.Colors.PRIMARY),
                        title=ft.Text(city.name),
                        subtitle=ft.Text(city.country),
                        on_click=lambda e, c=city: page.run_task(open_saved_city, c),
                        trailing=ft.IconButton(
                            ft.Icons.DELETE_OUTLINE,
                            tooltip="Remove",
                            on_click=lambda e, c=city: delete_saved_city(c),
                        ),
                    )
                )
                for city in state.store.cities
            ]
        else:
            items = [
                ft.Container(
                    padding=40,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Column(
                        [
                            ft.Icon(ft.Icons.BOOKMARK_BORDER, size=48),
                            ft.Text("No saved cities yet", size=18, weight=ft.FontWeight.BOLD),
                            ft.Text("Tap the bookmark on the Weather screen to save a city.", text_align=ft.TextAlign.CENTER),
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                )
            ]
        return ft.View(
            route="/saved",
            appbar=ft.AppBar(title=ft.Text("Saved cities"), bgcolor=ft.Colors.PRIMARY_CONTAINER),
            navigation_bar=nav_bar(1),
            padding=GAP,
            scroll=ft.ScrollMode.AUTO,
            controls=items,
        )

    # ---------- routing ----------

    def render(e=None):
        page.views.clear()
        page.views.append(saved_view() if page.route == "/saved" else home_view())
        page.update()

    page.on_route_change = render
    render()
    page.run_task(load_weather, state.city)


if __name__ == "__main__":
    ft.run(main)
