from contextlib import contextmanager
from typing import Generator
from menu import left_menu
from nicegui import ui
from nicegui.elements.header import Header
from nicegui.elements.left_drawer import LeftDrawer
from nicegui.elements.footer import Footer

@contextmanager
def frame(navtitle: str) -> Generator[None, None, None]:
    """Custom page frame to share the same styling and behavior across all pages"""
    ui.colors(
        primary="#035173",
        secondary="#667082",
        accent="#b163bf",
        dark="#232b34",
        positive="#44c964",
        negative="#d63a3a",
        info="#1890b5",
        warning="#e8c054",
    )
    with ui.header(elevated=True).classes(
        replace="p-3 justify-between text-white row items-center"
    ) as header_instance: # Renamed to avoid conflict if Header type is imported as Header
        header_instance: Header = header_instance # Assigning type hint
        ui.button(on_click=lambda: left_drawer_instance.toggle(), icon="menu").props(
            "flat color=white"
        )
        ui.label(navtitle if navtitle else "TomorrowLab").classes("font-bold") # Use navtitle

    with ui.left_drawer(value=False).classes("bg-gray-100") as left_drawer_instance: # Renamed
        left_drawer_instance: LeftDrawer = left_drawer_instance # Assigning type hint
        left_menu()

    with ui.footer(value=False) as footer_instance: # Renamed
        footer_instance: Footer = footer_instance # Assigning type hint
        ui.label("TaeyoonKim@2023; deepthought@postech.ac.kr")

    # For ui.page_sticky and ui.button, the variables are not captured with 'as', so direct hints aren't typical.
    # These create elements but are not assigned to variables that are later referenced by these names.
    with ui.page_sticky(position="bottom-right", x_offset=20, y_offset=20):
        # btn_contact_support: Element = ui.button(...) # Example if we were to type hint it
        ui.button(on_click=footer_instance.toggle, icon="contact_support").props("fab")

    with ui.column().classes("absolute-center items-center"): # This ui.column is also not assigned to a variable
        yield
