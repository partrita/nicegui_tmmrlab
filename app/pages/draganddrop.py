from __future__ import annotations

from typing import Callable, Optional, Protocol

from nicegui import ui


class Item(Protocol):
    title: str


# The forward declaration of Card is not needed due to `from __future__ import annotations`
dragged: Optional[Card] = None


class Column(ui.column): # Renamed from column
    def __init__(
        self, name: str, on_drop: Optional[Callable[[Item, str], None]] = None
    ) -> None:
        super().__init__()
        with self.classes("bg-blue-grey-2 w-60 p-4 rounded shadow-2"):
            ui.label(name).classes("text-bold ml-1")
        self.name: str = name # Added type hint for instance variable
        self.on("dragover.prevent", self.highlight)
        self.on("dragleave", self.unhighlight)
        self.on("drop", self.move_card)
        self.on_drop: Optional[Callable[[Item, str], None]] = on_drop # Added type hint

    def highlight(self) -> None:
        self.classes(remove="bg-blue-grey-2", add="bg-blue-grey-3")

    def unhighlight(self) -> None:
        self.classes(remove="bg-blue-grey-3", add="bg-blue-grey-2")

    def move_card(self) -> None:
        global dragged
        assert dragged is not None, "dragged item should not be None here"
        self.unhighlight()
        # dragged is an instance of Card.
        # We need to remove the original dragged card from its parent.
        if dragged.parent_slot and dragged.parent_slot.parent:
             dragged.parent_slot.parent.remove(dragged)
        else:
            # This case should ideally not happen if dragged is a proper UI element on the page.
            # Consider logging a warning or handling this state if it's possible.
            print(f"Warning: Dragged card '{dragged.item.title}' has no parent to be removed from.")


        with self: # 'self' is the target Column instance
            # Create a new card in the new column
            Card(dragged.item) # Use the new class name Card
        
        if self.on_drop:
            self.on_drop(dragged.item, self.name)
        dragged = None


class Card(ui.card): # Renamed from card
    def __init__(self, item: Item) -> None:
        super().__init__()
        self.item: Item = item # Added type hint for instance variable
        with self.props("draggable").classes("w-full cursor-pointer bg-grey-1"):
            ui.label(item.title)
        self.on("dragstart", self.handle_dragstart)

    def handle_dragstart(self) -> None:
        global dragged
        # 'self' is an instance of Card
        dragged = self
