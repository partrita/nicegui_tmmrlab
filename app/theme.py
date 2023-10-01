from contextlib import contextmanager

from menu import left_menu

from nicegui import ui


@contextmanager
def frame(navtitle: str):
    """Custom page frame to share the same styling and behavior across all pages"""
    ui.colors(
        primary="#035173",
        secondary="#667082",
        accent="#b163bf",
        dark="#232b34",
        #   'dark-page'='#232b34',
        positive="#44c964",
        negative="#d63a3a",
        info="#1890b5",
        warning="#e8c054",
        #   background='#f5f5f2',
    )
    with ui.header(elevated=True).classes(
        replace="p-3 justify-between text-white row items-center"
    ) as header:
        ui.button(on_click=lambda: left_drawer.toggle(), icon="menu").props(
            "flat color=white"
        )
        ui.label("TomorrowLab").classes("font-bold")

    with ui.left_drawer(value=False).classes("bg-gray-100") as left_drawer:
        left_menu()

    with ui.footer(value=False) as footer:
        ui.label("TaeyoonKim@2023; deepthought@postech.ac.kr")

    with ui.page_sticky(position="bottom-right", x_offset=20, y_offset=20):
        ui.button(on_click=footer.toggle, icon="contact_support").props("fab")

    with ui.column().classes("absolute-center items-center"):
        yield
