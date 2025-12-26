from config.config import PATHS
from utils.utils import CreateGameLogger

from pathlib import Path

class PathsCreator():
    def __init__(self):
        self.constant_parser = PATHS()
        self.logger = CreateGameLogger()
        
        self.PATH_TO_FOLDER_FOR_STORING_JSON = self.constant_parser.PATH_TO_FOLDER_FOR_STORING_JSON
        self.GAME_DATA_DIR = Path(self.PATH_TO_FOLDER_FOR_STORING_JSON)
        self.PATH_TO_FOLDER_FOR_STORING_APP_LOG = Path(self.constant_parser.PATH_TO_FOLDER_FOR_STORING_APP_LOG)
        self.PATHS_FOR_STORING_GAME_MODES_STATS = Path(self.PATHS_FOR_STORING_GAME_MODES_STATS)
    
    def create_init_paths(self) -> None:
        self.GAME_DATA_DIR.mkdir(exist_ok=True)
        self.PATH_TO_FOLDER_FOR_STORING_APP_LOG.mkdir(exist_ok=True)
        for path in self.PATHS_FOR_STORING_GAME_MODES_STATS:
            Path(self.GAME_DATA_DIR / path).mkdir(exist_ok=True)
            self.logger.record_log(message=f'The path has been created: {path}', log_type='info')
            

class PathsModer():
    def __init__(self):
        self.constant_parser = PATHS()
        self.PATH_MODE = self.constant_parser.PATH_MODE
        self.PATHS_FOR_STORING_GAME_MODES_STATS = self.constant_parser.PATHS_FOR_STORING_GAME_MODES_STATS
    
    def get_path_mode(self, mode: str) -> None:
        if mode == 'singleplayer':
            self.PATH_MODE = self.PATHS_FOR_STORING_GAME_MODES_STATS[1]
            self.constant_parser.PATH_MODE = self.PATH_MODE
        if mode == 'multiplayer':
            self.PATH_MODE = self.PATHS_FOR_STORING_GAME_MODES_STATS[0]
            self.constant_parser.PATH_MODE = self.PATH_MODE
        if mode == 'time_mode':
            self.PATH_MODE = self.PATHS_FOR_STORING_GAME_MODES_STATS[2]
            self.constant_parser.PATH_MODE = self.PATH_MODE