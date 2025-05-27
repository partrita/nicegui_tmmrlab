#!/usr/bin/env python3
from pathlib import Path
from typing import List # Added List
from nicegui import ui


def content() -> None:
    # ui.query(".nicegui-content").classes("p-3")  # remove padding from the main content
    folder: Path = ( # Typed folder
        Path(__file__).parent.parent / "static" / "slides"
    )  # image source: https://pixabay.com/
    files: List[str] = sorted(f.name for f in folder.glob("*.jpg")) # Typed files
    index: int = 0 # Typed index, though unused in current active code
    # Corrected syntax in commented-out slideshow logic:
    # slide = ui.image(f"/static/slides/{files[index]}")  # show the first image 
    
    for filename in files: # Renamed i to filename; filename is inferred as str from files: List[str]
        with ui.grid(columns=2):
            ui.label(filename).classes()
            ui.image(f"/static/slides/{filename}")
