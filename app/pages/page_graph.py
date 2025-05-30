from nicegui import ui
from random import randint


def content() -> None:
    with (
        ui.link(target="")
        .classes("row items-center font-bold")
        .style("text-decoration: none")
    ):
        ui.icon("functions").classes("")
        ui.label("Line graph plotting app")

    chart = ui.chart({"title": False, "series": [{"data": [randint(0, 100)]}]}).classes(
        "h-50 w-50"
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
