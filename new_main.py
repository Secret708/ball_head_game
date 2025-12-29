from constant_manager.constant_gui import App
from utils.paths_utils import PathsCreator

creator = PathsCreator()
creator.create_init_paths()

app = App()
app.run_app()