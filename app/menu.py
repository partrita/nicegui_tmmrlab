from nicegui import ui

def menu() -> None:
    # result = ui.label().classes('mr-auto')
    # with ui.row().classes('w-full items-center'):      
    # ui.button(on_click=lambda: right_drawer.toggle(), icon='menu').props('flat color=white')
    with ui.button(icon='menu').props('flat color=white'):
        with ui.menu() as menu:
            # ui.link('Home', '/').classes(replace='text-white')
            # ui.link('Resume', '/a').classes(replace='text-white')
            # ui.link('Blog', '/b').classes(replace='text-white')
            # ui.link('About', '/c').classes(replace='text-white')
            ui.menu_item('Home', on_click=lambda: ui.open('/'))
            # ui.menu_item('About', on_click=lambda: ui.open('about'))
            ui.menu_item('Plot', on_click=lambda: ui.open('/plot'))
            ui.menu_item('Tools', on_click=lambda: ui.open('/tools'))
            ui.menu_item('Test', on_click=lambda: ui.open('/c'))
            ui.separator()
            ui.menu_item('Blog', on_click=lambda: ui.open('https://partrita.github.io/'))
            ui.menu_item('Close', on_click=menu.close)