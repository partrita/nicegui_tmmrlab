#!/usr/bin/env python3
from nicegui import ui
from nicegui.elements.tree import Tree # For type hinting tree
from nicegui.events import ValueChangeEventArguments # For type hinting lambda event
from typing import List, Dict, Any # For tree_data structure

# Define a more specific type for tree nodes if desired, for now using Dict[str, Any]
TreeNode = Dict[str, Any]
TreeData = List[TreeNode]

def content() -> None:
    tree_data: TreeData = [
        {"id": "numbers", "icon": "tag", "children": [{"id": "1"}, {"id": "2"}]},
        {
            "id": "letters",
            "icon": "text_fields",
            "children": [{"id": "A"}, {"id": "B"}],
        },
    ]
    tree: Tree = ui.tree( # Typed tree
        tree_data,
        label_key="id",
        # e is implicitly ValueChangeEventArguments; e.value is Any (typically the 'id' of the node)
        on_select=lambda e: ui.notify(e.value), 
    )

    tree.add_slot(
        "default-header",
        r"""
        <div class="row items-center">
            <q-icon :name="props.node.icon || 'share'" color="orange" size="28px" class="q-mr-sm" />
            <div class="text-weight-bold text-primary">{{ props.node.id }}</div>
        </div>
    """,
    )

    with tree.add_slot("default-body"):
        ui.label("This is some default content.").classes(
            "ml-8 text-weight-light text-black"
        )
