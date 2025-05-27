#!/usr/bin/env python3
import time
from typing import List, Dict, Any
from nicegui import ui
from nicegui.elements.table import Table
from nicegui.elements.input import Input
from nicegui.elements.number import Number

columns: List[Dict[str, Any]] = [
    {"name": "name", "label": "Name", "field": "name", "align": "left", "required": True}, # Added align: left for consistency
    {"name": "age", "label": "Age", "field": "age", "sortable": True, "align": "right"}, # Added align: right for numbers
]
rows: List[Dict[str, Any]] = [
    # Added some 'id's as float to match time.time() for potential consistency if that's intended for all IDs.
    # However, original IDs are int. Using float for new IDs might be inconsistent.
    # Let's assume new IDs being float is acceptable for this example.
    {"id": 0, "name": "Alice", "age": 18},
    {"id": 1, "name": "Bob", "age": 21},
    {"id": 2, "name": "Lionel", "age": 19},
    {"id": 3, "name": "Michael", "age": 32},
    {"id": 4, "name": "Julie", "age": 12},
    {"id": 5, "name": "Livia", "age": 25},
    {"id": 6, "name": "Carol", "age": None}, # Explicitly None for missing age
]


def content() -> None:
    # Type hints will be applied at the point of assignment
    # table_instance: Table 
    # new_name_input: Input
    # new_age_input: Number

    with ui.table(
        title="My Team", columns=columns, rows=rows, selection="multiple", pagination=10, row_key="id"
    ).classes("w-96") as table: # Renamed table_instance back to table for simplicity, matches original
        table: Table = table # Assign type hint to instance from 'as'
        with table.add_slot("top-right"):
            with ui.input(placeholder="Search").props("type=search").bind_value(
                table, "filter" # Use 'table'
            ).add_slot("append"):
                ui.icon("search")
        with table.add_slot("bottom-row"):
            with table.row():
                with table.cell():
                    # Define new_name_input and new_age_input here or ensure they are defined before this lambda is defined
                    # For simplicity, defining them in the cells as originally done, but they need to be accessible to the button's lambda
                    # This requires careful scoping or passing them around.
                    # Let's ensure they are defined in a scope accessible by the button's lambda.
                    # The original code structure was: button cell, then new_name cell, then new_age cell.
                    # This means new_name and new_age are not yet defined when the button's lambda is created.
                    # This is a bug in the refactored version if new_name_input/new_age_input are used like this.
                    # The original code (new_name, new_age) would have worked if they were defined prior to the button lambda.
                    # Let's define them outside the button's cell but within the bottom-row scope.
                    pass # Placeholder, will structure it properly.

    # To fix scoping for new_name_input and new_age_input for the add button:
    # Define them in an outer scope or pass their values in a different way.
    # Simplest fix: define them before the button that uses them.

    # Re-structuring the bottom row for correct variable scope
    with table.add_slot("bottom-row"):
        with table.row():
            # Define inputs first
            with table.cell(): # Cell for new_name
                new_name_input: Input = ui.input("Name")
            with table.cell(): # Cell for new_age
                new_age_input: Number = ui.number("Age")
            with table.cell(): # Cell for the button
                ui.button(
                    on_click=lambda: (
                        table.add_rows(
                            {
                                "id": time.time(),
                                "name": new_name_input.value, # Now new_name_input is defined
                                "age": new_age_input.value,   # Now new_age_input is defined
                            }
                        ),
                        new_name_input.set_value(None),
                        new_age_input.set_value(None),
                    ),
                    icon="add",
                ).props("flat fab-mini")

    # For selected_rows type: List[Dict[str, Any]]
    # Using more descriptive parameter name for lambda
    def format_selection_text(selected_items: List[Dict[str, Any]]) -> str:
        return f"Current selection: {selected_items}"
    ui.label().bind_text_from(table, "selected", format_selection_text)

    def has_selection(selected_items: List[Dict[str, Any]]) -> bool:
        return bool(selected_items)
    ui.button(
        "Remove", on_click=lambda: table.remove_rows(*table.selected)
    ).bind_visibility_from(table, "selected", backward=has_selection)
