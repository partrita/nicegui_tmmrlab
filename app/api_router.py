import theme

from nicegui import APIRouter, ui

router: APIRouter = APIRouter(prefix="/c")


@router.page("/")
def example_page() -> None:
    with theme.frame("Work in progress"):
        ui.label("Example list").classes("text-h4 text-grey-8")
        for i in range(1, 4):
            ui.link(f"Item {i}", f"{router.prefix}/items/{i}").classes("text-xl text-grey-8")


@router.page("/items/{id}", dark=True)
def item(id: str) -> None:
    with theme.frame(f"- Example {id} -"):
        ui.label(f"Item  #{id}").classes("text-h4 text-grey-8")
        ui.link("go back", router.prefix).classes("text-xl text-grey-8")
