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
        ui.button(on_click=lambda: left_drawer.toggle(), icon='menu').props('flat color=white')
        ui.label(navtitle)
        ui.label('tomorrowlab').classes('font-bold')
        # with ui.row():
        #     menu()
    with ui.left_drawer(top_corner=False, bottom_corner=False, fixed=False).style('background-color: #d7e3f4') as left_drawer:
        with ui.column():
          ui.label('LEFT DRAWER')
          ui.link('Home', '/')
          ui.link('Line plot', '/plot')
          ui.link('Toolbox', '/toolbox')
          ui.link('Example', '/c')
          ui.separator()
          ui.link('Blog', 'https://partrita.github.io/')
          # ui.link('Close', on_click=menu.close)
    with ui.column().classes('absolute-center items-center'):
        yield
    # with ui.right_drawer(fixed=False).style('background-color: #ebf1fa').props('bordered') as right_drawer:
        # ui.label('RIGHT DRAWER')
    with ui.footer().style('background-color: #D1CFCF'):
        ui.label('TaeyoonKim@2023')

        