from nicegui import ui, Tailwind

title_style = Tailwind().text_color("black-600").font_weight("bold")
link_style = Tailwind().text_color("grey-8").text_align("left")


def left_menu() -> None:
    with ui.column().classes():
        with ui.row():
            ui.icon("menu_book", color="").classes("text-xl")
            ui.label("Side menu").tailwind(title_style)
        ui.link("Home", "/").tailwind(link_style)
        ui.link("About", "/about").tailwind(link_style)
        ui.link("Blog", "https://partrita.github.io/").tailwind(link_style)
        ui.separator()
        with ui.row():
            ui.icon("handyman", color="").classes("text-xl")
            ui.label("Toolbox").tailwind(title_style)
        ui.link("더하기", "/toolbox/sum").tailwind(link_style)
        ui.link("곱하기", "/toolbox/multi").tailwind(link_style)
        ui.link("버퍼 계산기", "/toolbox/cal_buffer").tailwind(link_style)
        ui.link("버퍼 희석 계산기", "/toolbox/cal_buffer_dilute").tailwind(link_style)
        ui.link("선형 유속 계산기", "/toolbox/cal_linearflow").tailwind(link_style)
        ui.link("부피 유속 계산기", "/toolbox/cal_flowrate").tailwind(link_style)
        ui.link("Residence time 계산기", "/toolbox/cal_residence").tailwind(
            link_style
        )
        ui.link("단백질 농도 계산기", "/toolbox/cal_protein_mol").tailwind(link_style)
        ui.link("단백질 변환", "/toolbox/trans_dna").tailwind(link_style)
        ui.separator()
        with ui.row():
            ui.icon("extension", color="").classes("text-xl")
            ui.label("Web apps").tailwind(title_style)
        ui.link("Analog clock", "/clock").tailwind(link_style)
        ui.link("Data frame", "/dataframe").tailwind(link_style)
        ui.link("Slideshow", "/slideshow").tailwind(link_style)
        ui.link("LinePlot", "/plot").tailwind(link_style)
        ui.link("Todo list", "/todos").tailwind(link_style)
        ui.link("Kanban board", "/cards").tailwind(link_style)
        ui.link("Table and tab", "/table").tailwind(link_style)
        ui.link("Slots", "/slots").tailwind(link_style)
        ui.link("Chat", "/chat").tailwind(link_style)
