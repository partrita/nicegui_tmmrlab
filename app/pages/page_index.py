from nicegui import ui
from datetime import datetime
from nicegui.elements.label import Label # For type hinting label

def content() -> None:
    ui.image("/static/home_image.jpg").classes("h-128 max-h-full w-screen") # h-128 is a large fixed height
    ui.label("Work in progress").classes("text-h2 font-bold")
    with ui.link(target="https://nicegui.io").classes("row items-center").style(
        "text-decoration: none"
    ):
        ui.icon("recommend").classes("mr-2")
        ui.label("nicegui.io")
    with ui.row().classes('items-center'): # Added items-center for vertical alignment if desired
        ui.label("현재 서버타임: ").classes("text-xl")
        label: Label = ui.label().classes("text-xl") # Typed label
        ui.timer(1.0, lambda: label.set_text(f"{datetime.now():%X}"))
