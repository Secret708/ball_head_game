from config.config import PATHS
from utils.utils import CreateGameLogger

from pathlib import Path

class PathsCreator():
    """_summary_
    """
    def __init__(self):
        """_summary_
        """
        self.paths_parser = PATHS()
        self.logger = CreateGameLogger()
        
        self.PATH_TO_FOLDER_FOR_STORING_JSON = self.paths_parser.PATH_TO_FOLDER_FOR_STORING_JSON
        self.GAME_DATA_DIR = Path(self.PATH_TO_FOLDER_FOR_STORING_JSON)
        self.PATH_TO_FOLDER_FOR_STORING_APP_LOG = Path(self.paths_parser.PATH_TO_FOLDER_FOR_STORING_APP_LOG)
        self.PATHS_FOR_STORING_GAME_MODES_STATS = Path(self.PATHS_FOR_STORING_GAME_MODES_STATS)
        self.GAME_GRAPHICS_DIR = Path(self.paths_parser.PATH_TO_FOLDER_FOR_STORING_GRAPHICS)
    
    def create_init_paths(self) -> None:
        """_summary_

        Returns:
            _type_: _description_
        """
        self.GAME_DATA_DIR.mkdir(exist_ok=True)
        self.GAME_GRAPHICS_DIR.mkdir(exist_ok=True)
        self.PATH_TO_FOLDER_FOR_STORING_APP_LOG.mkdir(exist_ok=True)
        for path in self.PATHS_FOR_STORING_GAME_MODES_STATS:
            Path(self.GAME_DATA_DIR / path).mkdir(exist_ok=True)
            self.logger.record_log(message=f'The path has been created: {path}', log_type='info')
            
        return None

class PathsModer():
    """_summary_
    """
    def __init__(self):
        """_summary_
        """
        self.paths_parser = PATHS()
        
        self.PATH_MODE = self.paths_parser.PATH_MODE
        self.PATHS_FOR_STORING_GAME_MODES_STATS = self.paths_parser.PATHS_FOR_STORING_GAME_MODES_STATS
    
    def get_path_mode(self, mode: str) -> None:
        """_summary_

        Args:
            mode (str): _description_

        Returns:
            _type_: _description_
        """
        if mode == 'singleplayer':
            self.PATH_MODE = self.PATHS_FOR_STORING_GAME_MODES_STATS[1]
            self.paths_parser.PATH_MODE = self.PATH_MODE
        if mode == 'multiplayer':
            self.PATH_MODE = self.PATHS_FOR_STORING_GAME_MODES_STATS[0]
            self.paths_parser.PATH_MODE = self.PATH_MODE
        if mode == 'time_mode':
            self.PATH_MODE = self.PATHS_FOR_STORING_GAME_MODES_STATS[2]
            self.paths_parser.PATH_MODE = self.PATH_MODE
            
        return None