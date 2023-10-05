#!/usr/bin/env python3
from pathlib import Path

from nicegui import ui


def content() -> None:
    # ui.query(".nicegui-content").classes("p-3")  # remove padding from the main content
    folder = (
        Path(__file__).parent.parent / "static" / "slides"
    )  # image source: https://pixabay.com/
    files = sorted(f.name for f in folder.glob("*.jpg"))
    index = 0
    # slide = ui.image(files[index]}")  # show the first image
    for i in files:
        with ui.grid(columns=2):
            ui.label(i).classes()
            ui.image(f"/static/slides/{i}")
