from nicegui import ui, app


def content() -> None:
    # ui.image('/media/index.jpg')
    ui.image('https://picsum.photos/id/377/840/660').classes('h-48 w-96')
    ui.label('This is the home page.').classes('text-h4 font-bold text-grey-8')
    