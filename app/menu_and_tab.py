#!/usr/bin/env python3
from nicegui import ui

with ui.header().classes(
    replace="p-3 justify-between text-white row items-center"
) as header:
    ui.button(on_click=lambda: left_drawer.toggle(), icon="menu").props(
        "flat color=white"
    )
    ui.label("TomorrowLab").classes("font-bold")


with ui.left_drawer().classes("bg-gray-100") as left_drawer:
    ui.label("Side menu")


with ui.footer(value=False) as footer:
    ui.label("Footer")

with ui.page_sticky(position="bottom-right", x_offset=20, y_offset=20):
    ui.button(on_click=footer.toggle, icon="contact_support").props("fab")

ui.run(title="tomorrowlab", favicon="🔥")
