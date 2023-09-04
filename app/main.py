import api_router
import pages
import home_page
import theme

from nicegui import app, ui


# here we use our custom page decorator directly and just put the content creation into a separate function
@ui.page('/')
def index_page() -> None:
    with theme.frame(''):
        home_page.content()


# this call shows that you can also move the whole page creation into a separate file
pages.create()

# we can also use the APIRouter as described in https://nicegui.io/documentation/page#modularize_with_apirouter
app.include_router(api_router.router)

ui.run(title='Biohacker')