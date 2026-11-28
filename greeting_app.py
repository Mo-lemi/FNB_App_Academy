import flet as ft


def main(page: ft.Page):
    page.title = "Greeting App"

    name_field = ft.TextField(label="Enter your name", width=300)
    greeting_text = ft.Text(size=20)

    def greet_clicked(e):
        name = name_field.value.strip()
        greeting_text.value = f"Hello, {name}!" if name else "Please enter your name."
        page.update()

    greet_button = ft.ElevatedButton("Greet Me", on_click=greet_clicked)

    page.add(
        ft.Column(
            controls=[name_field, greet_button, greeting_text],
        )
    )


ft.app(target=main)
