from constant_manager.constant_gui import App
from managers.path_manager import PathsCreator

creator = PathsCreator()
creator.create_init_paths()

app = App()
app.run_app()