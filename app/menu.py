from nicegui import ui

title_style = "text-black-600 font-bold"
link_style = "text-grey-8 text-left"

def left_menu() -> None:
    with ui.column().classes():
        with ui.row():
            ui.icon("menu_book", color="").classes("text-xl")
            ui.label("Side menu").classes(title_style)
        ui.link("Home", "/").classes(link_style)
        ui.link("About", "/about").classes(link_style)
        ui.link("Blog", "https://partrita.github.io/").classes(link_style)
        ui.separator()
        with ui.row():
            ui.icon("handyman", color="").classes("text-xl")
            ui.label("Toolbox").classes(title_style)
        ui.link("더하기", "/toolbox/sum").classes(link_style)
        ui.link("곱하기", "/toolbox/multi").classes(link_style)
        ui.link("버퍼 계산기", "/toolbox/cal_buffer").classes(link_style)
        ui.link("버퍼 희석 계산기", "/toolbox/cal_buffer_dilute").classes(link_style)
        ui.link("선형 유속 계산기", "/toolbox/cal_linearflow").classes(link_style)
        ui.link("부피 유속 계산기", "/toolbox/cal_flowrate").classes(link_style)
        ui.link("Residence time 계산기", "/toolbox/cal_residence").classes(link_style)
        ui.link("단백질 농도 계산기", "/toolbox/cal_protein_mol").classes(link_style)
        ui.link("단백질 변환", "/toolbox/trans_dna").classes(link_style)
        ui.separator()
        with ui.row():
            ui.icon("extension", color="").classes("text-xl")
            ui.label("Web apps").classes(title_style)
        ui.link("Analog clock", "/clock").classes(link_style)
        ui.link("Data frame", "/dataframe").classes(link_style)
        ui.link("Slideshow", "/slideshow").classes(link_style)
        ui.link("LinePlot", "/plot").classes(link_style)
        ui.link("Todo list", "/todos").classes(link_style)
        ui.link("Kanban board", "/cards").classes(link_style)
        ui.link("Table and tab", "/table").classes(link_style)
        ui.link("Slots", "/slots").classes(link_style)
        ui.link("Chat", "/chat").classes(link_style)
