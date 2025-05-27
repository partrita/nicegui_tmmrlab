#!/usr/bin/env python3
from dataclasses import dataclass
from nicegui import ui
from . import draganddrop as dnd # dnd.Column and dnd.Card will be used
from nicegui.elements.input import Input # For type hinting title input

# Removed 'from typing import Any' as it should not be needed with specific types.

@dataclass
class ToDo: # This class matches the dnd.Item protocol (title: str)
    title: str


def handle_drop(todo: ToDo, location: str) -> None:
    ui.notify(f'"{todo.title}" is now in {location}')


def add(todo_title: str, target_column: dnd.Column) -> None: # Renamed params, typed column
    if todo_title: # Check if not empty string
        with target_column:
            dnd.Card(ToDo(todo_title)) # Use dnd.Card (renamed from card)


def content() -> None:
    todo_column: dnd.Column
    done_column: dnd.Column
    title_input: Input

    with ui.row():
        todo_column = dnd.Column("Todo", on_drop=handle_drop) # Use dnd.Column (renamed)

        with dnd.Column("Doing", on_drop=handle_drop) as doing_column: # Use dnd.Column
            # Add some initial cards to "Doing"
            dnd.Card(ToDo("Improve Documentation")) # Use dnd.Card
            dnd.Card(ToDo("Simplify Layouting"))
            dnd.Card(ToDo("Publish as Open Source"))
            dnd.Card(ToDo("Drag and drop!"))
        
        done_column = dnd.Column("Done", on_drop=handle_drop) # Use dnd.Column

    with ui.column():
        title_input = ui.input( # Assigned to title_input for clarity
            label="Task",
            validation={
                "Input too long": lambda value: len(value) < 20,
            },
        )
        title_input: Input = title_input # Type hint

        with ui.row():
            ui.button("Add", on_click=lambda: add(title_input.value, todo_column))
            
            def clear_last_done_card() -> None:
                # dnd.Column is a ui.column. Children are in default_slot.
                # The first child of dnd.Column is its title label.
                # We only want to remove dnd.Card instances.
                done_cards = [
                    child for child in done_column.default_slot.children 
                    if isinstance(child, dnd.Card)
                ]
                if done_cards:
                    done_column.remove(done_cards[-1]) # Remove the last card element
                    ui.notify("Removed last 'Done' card.")
                else:
                    ui.notify("No 'Done' cards to remove.")

            ui.button("Clear Last Done", on_click=clear_last_done_card) # Changed button text and logic
