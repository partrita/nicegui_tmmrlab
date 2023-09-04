from contextlib import contextmanager

from menu import menu

from nicegui import ui


@contextmanager
def frame(navtitle: str):
    '''Custom page frame to share the same styling and behavior across all pages'''
    ui.colors(
        primary='#035173',
      secondary='#667082',
      accent='#b163bf',
      dark='#232b34',
    #   'dark-page'='#232b34',
      positive='#44c964',
      negative='#d63a3a',
      info='#1890b5',
      warning='#e8c054',
    #   background='#f5f5f2',
      )
    with ui.header(elevated=True).classes('items-center justify-between text-white'):
        ui.label('Biohacker').classes('font-bold')
        ui.label(navtitle)
        with ui.row():
            menu()
    with ui.column().classes('absolute-center items-center'):
        yield
    with ui.footer().style('background-color: #D1CFCF'):
        ui.label('TaeyoonKim@2023')