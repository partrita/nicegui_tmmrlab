from nicegui import ui

def content() -> None:
    ui.image("/static/logo_biohacker.png").classes("h-48 w-48")
    ui.markdown('''
                ## About
                
                This web app was created using Python and Docker.

                As a biologist with a simultaneous interest in computer science, I am in the process of developing a basic calculator and web app essential for conducting biology experiments.
                ''')