import flet as ft


def main(page: ft.Page):
    page.title = "Two-View Greeting App"

    # Requirement 1: the entered name lives in a variable inside main,
    # so both views can use it.
    user_name = ""

    name_field = ft.TextField(label="Enter your name", width=300)

    def close_dialog(e):
        page.pop_dialog()

    empty_name_dialog = ft.AlertDialog(
        modal=True,
        title=ft.Text("Name required"),
        content=ft.Text("Please enter your name before continuing."),
        actions=[ft.TextButton("OK", on_click=close_dialog)],
    )

    async def continue_clicked(e):
        nonlocal user_name
        name = (name_field.value or "").strip()
        if not name:
            # Requirement 2: show an AlertDialog instead of navigating.
            page.show_dialog(empty_name_dialog)
            return
        user_name = name
        await page.push_route("/greeting")

    async def back_clicked(e):
        await page.push_route("/")

    def home_view():
        return ft.View(
            route="/",
            controls=[
                ft.Text("Welcome", size=30, weight=ft.FontWeight.BOLD),
                name_field,
                ft.Button("Continue", on_click=continue_clicked),
            ],
        )

    def greeting_view():
        return ft.View(
            route="/greeting",
            controls=[
                ft.Text(f"Hello, {user_name}!", size=30),
                ft.Button("Back", on_click=back_clicked),
            ],
        )

    def route_change(e=None):
        # Decide which view(s) to show based on the current route.
        page.views.clear()
        page.views.append(home_view())
        if page.route == "/greeting":
            page.views.append(greeting_view())
        page.update()

    async def view_pop(e):
        # Handles the AppBar/system back gesture on the greeting view.
        await page.push_route("/")

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    route_change()


# Requirement 3: start the app with ft.run(main).
ft.run(main)
