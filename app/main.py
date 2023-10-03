from nicegui import app, ui
import theme
from pathlib import Path
import api_router
from toolbox import views as tool_view
from pages import (
    page_index,
    page_about,
    page_clock,
    page_graph,
    page_pandas,
    page_slideshow,
    page_slots,
    page_todolist,
    page_trello_card,
    page_table_tab,
)

folder = Path(__file__).parent / "static"
app.add_static_files("/static", folder)


# here we use our custom page decorator directly and just put the content creation into a separate function
@ui.page("/")
def index_page() -> None:
    with theme.frame(""):
        page_index.content()


@ui.page("/about")
def index_page() -> None:
    with theme.frame(""):
        page_about.content()


@ui.page("/clock")
def plot_page() -> None:
    with theme.frame(""):
        page_clock.content()


@ui.page("/plot")
def plot_page() -> None:
    with theme.frame(""):
        page_graph.content()


@ui.page("/dataframe")
def dataframe() -> None:
    with theme.frame(""):
        page_pandas.content()


# TODO fix it
@ui.page("/slideshow")
def slideshow() -> None:
    with theme.frame(""):
        page_slideshow.content()


@ui.page("/slots")
def slots() -> None:
    with theme.frame(""):
        page_slots.content()


@ui.page("/todos")
def todos() -> None:
    with theme.frame(""):
        page_todolist.content()


@ui.page("/cards")
def cards() -> None:
    with theme.frame(""):
        page_trello_card.content()


@ui.page("/table")
def table() -> None:
    with theme.frame(""):
        page_table_tab.content()


# this call shows that you can also move the whole page creation into a separate file
# tool_view.create()

# we can also use the APIRouter as descPribed in https://nicegui.io/documentation/page#modularize_with_apirouter
app.include_router(api_router.router)

app.include_router(tool_view.router)

ui.run(title="tomorrowlab", favicon="🔥")
