from nicegui import app, ui
import api_router
from pages import (
    page_index, page_about,
    page_clock, plot_graph)
from toolbox import views as tool_view
import theme

app.add_static_files("/static", "static")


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
        plot_graph.content()


# this call shows that you can also move the whole page creation into a separate file
# tool_view.create()

# we can also use the APIRouter as descPribed in https://nicegui.io/documentation/page#modularize_with_apirouter
app.include_router(api_router.router)

app.include_router(tool_view.router)

ui.run(title="tomorrowlab", favicon="🔥")
