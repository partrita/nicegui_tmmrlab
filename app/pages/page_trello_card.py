#!/usr/bin/env python3
from dataclasses import dataclass
from nicegui import ui
from . import draganddrop as dnd
from typing import Any


@dataclass
class ToDo:
    title: str


def handle_drop(todo: ToDo, location: str) -> None:
    ui.notify(f'"{todo.title}" is now in {location}')


def add(todo: str, column: Any) -> None:
    if todo != "":
        with column:
            dnd.card(ToDo(todo))


def content() -> None:
    with ui.row():
        todo_column = dnd.column("Todo", on_drop=handle_drop)

        with dnd.column("Doing", on_drop=handle_drop):
            dnd.card(ToDo("Improve Documentation"))
            dnd.card(ToDo("Simplify Layouting"))
            dnd.card(ToDo("Publish as Open Source"))
            dnd.card(ToDo("Drag and drop!"))
        done_column = dnd.column("Done", on_drop=handle_drop)

    with ui.column():
        title = ui.input(
            label="Task",
            validation={
                "Input too long": lambda value: len(value) < 20,
            },
        )

        with ui.row():
            ui.button("Add", on_click=lambda: add(title.value, todo_column))
            ui.button(
                "Clear",
                on_click=lambda: done_column.remove(-1)
                if len(list(done_column)) > 1
                else None,
            )
