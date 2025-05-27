from nicegui import ui
from random import randint
from nicegui.elements.chart import Chart # For type hinting chart

def content() -> None:
    # Using ui.row for non-interactive title/header as ui.link with empty target might be confusing
    with ui.row().classes("row items-center font-bold"): # Changed from ui.link
        ui.icon("functions").classes("") # Consider adding mr-2 like in page_clock.py if spacing is desired
        ui.label("Line graph plotting app")

    chart: Chart = ui.chart({"title": False, "series": [{"data": [randint(0, 100)]}]}).classes( # Typed chart
        "h-50 w-50" # Note: h-50 and w-50 might need Tailwind JIT or specific setup if not standard Tailwind sizes.
    )

    def add() -> None:
        chart.options["series"][0]["data"].append(randint(0, 100))
        chart.update()

    def clear() -> None:
        chart.options["series"][0]["data"].clear()
        ui.update(chart)

    with ui.row():
        ui.button("Add", on_click=add)
        ui.button("Clear", on_click=clear)
