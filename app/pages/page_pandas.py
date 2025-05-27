#!/usr/bin/env python3
import pandas as pd
from pandas.api.types import is_bool_dtype, is_numeric_dtype
from typing import Any, Callable # Added Any, Callable
from nicegui import ui
from nicegui.element import Element # Added Element

df: pd.DataFrame = pd.DataFrame( # Typed df
    data={
        "col1": list(range(4)), # Simplified [x for x in range(4)]
        "col2": ["This", "column", "contains", "strings."],
        "col3": [x / 4.0 for x in range(4)], # Ensured float division for clarity
        "col4": [True, False, True, False],
    }
)


def update(*, df: pd.DataFrame, r: int, c: int, value: Any) -> None: # value: any -> Any
    df.iat[r, c] = value
    ui.notify(f"Set ({r}, {c}) to {value}")


def content() -> None:
    with ui.grid(rows=len(df.index) + 1).classes("grid-flow-col"):
        # Assuming df.columns are strings for 'col' type hint
        for c, col_name in enumerate(df.columns): # Renamed col to col_name for clarity
            col_name: str = str(col_name) # Ensure col_name is str, hint it
            ui.label(col_name).classes("font-bold")
            # df.loc[:, col_name] gives a Series. Iterating over it gives cell values.
            for r, cell_value in enumerate(df.loc[:, col_name]): # Renamed row to cell_value
                cell_value: Any # Type for cell_value
                
                # Determine the input class based on column data type
                input_cls: Callable[..., Element] # More specific than just Callable
                if is_bool_dtype(df[col_name].dtype):
                    input_cls = ui.checkbox
                elif is_numeric_dtype(df[col_name].dtype):
                    input_cls = ui.number
                else:
                    input_cls = ui.input
                
                # Create the input element
                # event type for on_change can be nicegui.events.ValueChangeEventArguments,
                # but using Any for simplicity as event.value is the primary interest.
                input_cls(
                    value=cell_value,
                    # Correctly capture r and c for the lambda for each cell
                    on_change=lambda event_data, captured_r=r, captured_c=c: update(
                        df=df, r=captured_r, c=captured_c, value=event_data.value
                    ),
                )
