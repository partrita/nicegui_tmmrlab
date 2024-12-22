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
from typing import List, Tuple

folder = Path(__file__).parent / "static"
app.add_static_files("/static", folder)


# here we use our custom page decorator directly and just put the content creation into a separate function
@ui.page("/")
def index_page() -> None:
    with theme.frame(""):
        page_index.content()


@ui.page("/about")
def about_page() -> None:
    with theme.frame(""):
        page_about.content()


@ui.page("/clock")
def clock_page() -> None:
    with theme.frame(""):
        page_clock.content()


@ui.page("/plot")
def plot_page() -> None:
    with theme.frame(""):
        page_graph.content()


@ui.page("/dataframe")
def dataframe_page() -> None:
    with theme.frame(""):
        page_pandas.content()


# TODO fix it
@ui.page("/slideshow")
def slideshow_page() -> None:
    with theme.frame(""):
        page_slideshow.content()


@ui.page("/slots")
def slots_page() -> None:
    with theme.frame(""):
        page_slots.content()


@ui.page("/todos")
def todos_page() -> None:
    with theme.frame(""):
        page_todolist.content()


@ui.page("/cards")
def cards_page() -> None:
    with theme.frame(""):
        page_trello_card.content()


@ui.page("/table")
def table_page() -> None:
    with theme.frame(""):
        page_table_tab.content()


# Chat app

#!/usr/bin/env python3
from datetime import datetime
from typing import List, Tuple
from uuid import uuid4

from nicegui import Client, ui

messages: List[Tuple[str, str, str, str]] = []


@ui.refreshable
async def chat_messages(own_id: str) -> None:
    for user_id, avatar, text, stamp in messages:
        ui.chat_message(text=text, stamp=stamp, avatar=avatar, sent=own_id == user_id)
    await ui.run_javascript(
        "window.scrollTo(0, document.body.scrollHeight)", respond=False
    )


@ui.page("/chat")
async def main(client: Client) -> None:
    def send() -> None:
        stamp = datetime.utcnow().strftime("%X")
        messages.append((user_id, avatar, text.value, stamp))
        text.value = ""
        chat_messages.refresh()

    user_id = str(uuid4())
    avatar = f"https://robohash.org/{user_id}?bgset=bg2"

    anchor_style = r"a:link, a:visited {color: inherit !important; text-decoration: none; font-weight: 500}"
    ui.add_head_html(f"<style>{anchor_style}</style>")
    with ui.footer().classes("bg-white"), ui.column().classes(
        "w-full max-w-3xl mx-auto my-6"
    ):
        with ui.row().classes("w-full no-wrap items-center"):
            with ui.avatar().on("click", lambda: ui.open(main)):
                ui.image(avatar)
            text = (
                ui.input(placeholder="message")
                .on("keydown.enter", send)
                .props("rounded outlined input-class=mx-3")
                .classes("flex-grow")
            )
        ui.markdown("simple chat app built with [NiceGUI](https://nicegui.io)").classes(
            "text-xs self-end mr-8 m-[-1em] text-primary"
        )

    await client.connected()  # chat_messages(...) uses run_javascript which is only possible after connecting
    with ui.column().classes("w-full max-w-2xl mx-auto items-stretch"):
        await chat_messages(user_id)


# this call shows that you can also move the whole page creation into a separate file
# tool_view.create()

# we can also use the APIRouter as descPribed in https://nicegui.io/documentation/page#modularize_with_apirouter
app.include_router(api_router.router)

app.include_router(tool_view.router)

ui.run(title="tomorrowlab", favicon="🔥")
