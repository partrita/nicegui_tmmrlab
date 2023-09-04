from nicegui import ui

def menu() -> None:
    # result = ui.label().classes('mr-auto')
    # with ui.row().classes('w-full items-center'):      
    with ui.icon('menu', color='white'):
        with ui.menu() as menu:
            # ui.link('Home', '/').classes(replace='text-white')
            # ui.link('Resume', '/a').classes(replace='text-white')
            # ui.link('Blog', '/b').classes(replace='text-white')
            # ui.link('About', '/c').classes(replace='text-white')
            ui.menu_item('Home', on_click=lambda: ui.open('/'))
            ui.menu_item('About', on_click=lambda: ui.open('/a'))
            ui.menu_item('Tools', on_click=lambda: ui.open('/b'))
            ui.menu_item('Blog', on_click=lambda: ui.open('/c'))
            ui.separator()
            ui.menu_item('Close', on_click=menu.close)