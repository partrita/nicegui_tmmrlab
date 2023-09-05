import theme
import style
from nicegui import ui


def create() -> None:

    @ui.page('/about')
    def example_page_a():
        with theme.frame('- Example A -'):
            ui.label('Example A').classes('text-h4 text-grey-8')

    @ui.page('/b')
    def example_page_b():
        with theme.frame('- Example B -'):
            ui.label('Example B').classes('text-h4 text-grey-8')
    
    @ui.page('/tools')
    def page_tools():
        with theme.frame('Simple calculator'):
            style.heading("Tools")
            ui.label('Simple calculator').classes('text-h4 text-grey-8')
            ui.markdown('''This is **Markdown**.''')
            with ui.tabs().classes('w-full') as tabs:
                one = ui.tab('One')
                two = ui.tab('Two')
            with ui.tab_panels(tabs, value=two).classes('w-full'):
                with ui.tab_panel(one):
                    ui.label('First tab')
                with ui.tab_panel(two):
                    ui.label('Second tab')
    
