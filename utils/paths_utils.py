from pathlib import Path

class PathsCreator():
    """
        Class for creating initialization paths
    """
    def __init__(self, config):
        """Initialize the necessary class objects and constants
        
        Args:
            config (Any): a class that stores objects of other classes for accessing them
        """        
        self.config = config
        
        self.PATH_TO_FOLDER_FOR_STORING_JSON = self.config.paths.PATH_TO_FOLDER_FOR_STORING_JSON
        self.GAME_DATA_DIR = Path(self.PATH_TO_FOLDER_FOR_STORING_JSON)
        self.PATH_TO_FOLDER_FOR_STORING_APP_LOG = Path(self.config.paths.PATH_TO_FOLDER_FOR_STORING_APP_LOG)
        self.PATHS_FOR_STORING_GAME_MODES_STATS = self.config.paths.PATHS_FOR_STORING_GAME_MODES_STATS
        self.GAME_GRAPHICS_DIR = Path(self.config.paths.PATH_TO_FOLDER_FOR_STORING_GRAPHICS)
    
    def create_init_paths(self) -> None:
        """Сreates the necessary initialization paths

        Returns:
            None: creates paths
        """
        self.GAME_DATA_DIR.mkdir(parents=True, exist_ok=True)
        self.GAME_GRAPHICS_DIR.mkdir(parents=True, exist_ok=True)
        self.PATH_TO_FOLDER_FOR_STORING_APP_LOG.mkdir(parents=True, exist_ok=True)
        for path in self.PATHS_FOR_STORING_GAME_MODES_STATS:
            Path(self.GAME_DATA_DIR / path).mkdir(parents=True, exist_ok=True)

        for path in self.PATHS_FOR_STORING_GAME_MODES_STATS:
            Path(self.GAME_GRAPHICS_DIR / path).mkdir(parents=True, exist_ok=True)
        
        return None

class PathsModer():
    """
        The class that defines the PATH_MODE value
    """
    def __init__(self, config):
        """Initialize the necessary class objects and constants
        
        Args:
            config (Any): a class that stores objects of other classes for accessing them
        """
        self.config = config
        
        self.PATH_MODE = self.config.paths.PATH_MODE
        self.PATHS_FOR_STORING_GAME_MODES_STATS = self.config.paths.PATHS_FOR_STORING_GAME_MODES_STATS
    
    def get_path_mode(self, mode: str) -> None:
        """Overrides PATH_MODE depending on GAME_MODE

        Args:
            mode (str): GAME_NODE

        Returns:
            None: overwrites the PATH_MODE variable
        """
        if mode == 'singleplayer':
            self.PATH_MODE = self.PATHS_FOR_STORING_GAME_MODES_STATS[1]
        if mode == 'multiplayer':
            self.PATH_MODE = self.PATHS_FOR_STORING_GAME_MODES_STATS[0]
        if mode == 'time_mode':
            self.PATH_MODE = self.PATHS_FOR_STORING_GAME_MODES_STATS[2]
        
        self.config.paths.PATH_MODE = self.PATH_MODE
            
        return None
