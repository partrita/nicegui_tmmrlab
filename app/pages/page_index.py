from nicegui import ui
from datetime import datetime


def content() -> None:
    ui.image("/static/home_image.jpg").classes("h-128 max-h-full w-screen")
    ui.label("Work in progress.").classes("text-h4 font-bold text-grey-8")
    with ui.row():
        ui.label("현재 서버타임: ")
        label = ui.label()
        ui.timer(1.0, lambda: label.set_text(f"{datetime.now():%X}"))
