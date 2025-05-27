from nicegui import ui, Tailwind
from typing import List, Tuple, Dict

title_style: Tailwind = Tailwind().text_color("black-600").font_weight("bold")
link_style: Tailwind = Tailwind().text_color("grey-8").text_align("left")

# Define menu data structures
main_nav_links: List[Tuple[str, str]] = [
    ("Home", "/"),
    ("About", "/about"),
    ("Blog", "https://partrita.github.io/"),
]

menu_sections: List[Dict[str, any]] = [
    {
        "icon": "handyman",
        "label": "Toolbox",
        "links": [
            ("더하기", "/toolbox/sum"),
            ("곱하기", "/toolbox/multi"),
            ("버퍼 계산기", "/toolbox/cal_buffer"),
            ("버퍼 희석 계산기", "/toolbox/cal_buffer_dilute"),
            ("선형 유속 계산기", "/toolbox/cal_linearflow"),
            ("부피 유속 계산기", "/toolbox/cal_flowrate"),
            ("Residence time 계산기", "/toolbox/cal_residence"),
            ("단백질 농도 계산기", "/toolbox/cal_protein_mol"),
            ("단백질 변환", "/toolbox/trans_dna"),
        ],
    },
    {
        "icon": "extension",
        "label": "Web apps",
        "links": [
            ("Analog clock", "/clock"),
            ("Data frame", "/dataframe"),
            ("Slideshow", "/slideshow"),
            ("LinePlot", "/plot"),
            ("Todo list", "/todos"),
            ("Kanban board", "/cards"),
            ("Table and tab", "/table"),
            ("Slots", "/slots"),
            ("Chat", "/chat"),
        ],
    },
]

def left_menu() -> None:
    with ui.column().classes():
        # Main title for the side menu
        with ui.row():
            ui.icon("menu_book", color="").classes("text-xl")
            ui.label("Side menu").tailwind(title_style)

        # Main navigation links
        for text, path in main_nav_links:
            ui.link(text, path).tailwind(link_style)

        # Sections with headers and links
        for section in menu_sections:
            ui.separator()
            with ui.row():
                ui.icon(section["icon"], color="").classes("text-xl")
                ui.label(section["label"]).tailwind(title_style)
            for text, path in section["links"]:
                ui.link(text, path).tailwind(link_style)
