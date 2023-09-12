from nicegui import ui, app
from datetime import datetime

def content() -> None:
    ui.image('/static/home_image.jpg').classes('')
    ui.label('Work in progress.').classes('text-h4 font-bold text-grey-8')
    # ui.image('/media/index.jpg')
    with ui.row():
        ui.label("현재 서버타임: ")
        label = ui.label()
        ui.timer(1.0, lambda: label.set_text(f'{datetime.now():%X}'))
    #ui.image('https://picsum.photos/id/377/840/660').classes('h-48 w-96')
    #ui.chat_message('Hello world!',
    #            name='Robot',
    #            stamp='now',
    #            avatar='https://robohash.org/ui')
    
