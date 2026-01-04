import logging
from pathlib import Path

from config.config import PATHS, CustomizationGame, SystemGameCustomization
from utils.paths_utils import PathsModer

class CreateGameLogger():
    """
        Class for working with a game logger
    """
    def __init__(self):
        """
            Initialize the necessary class objects and constants
        """
        self.system_customization_parser = SystemGameCustomization()
        self.paths_moder = PathsModer()        
        self.path_parser = PATHS()
        self.customization_parser = CustomizationGame()
        
        self.GAME_MODE = self.system_customization_parser.GAME_MODE
        self.paths_moder.get_path_mode(mode=self.GAME_MODE)
        
        self.LOGGER_NAME = self.customization_parser.LOGGER_NAME
        self.PATH_TO_SAVE_LOG = self.path_parser.PATH_TO_GAME_LOG
        self.PATH_FOR_STORING_JSON = Path(self.path_parser.PATH_TO_FOLDER_FOR_STORING_JSON)
        self.PATH_MODE = self.path_parser.PATH_MODE
        self.game_logger = self.get_logger()
        
    def get_logger(self) -> any:
        """Receives a game logger

        Returns:
            any: returns the logger object
        """
        logging.basicConfig(
            level=logging.DEBUG,
            format='%(asctime)s - %(levelname)s - %(name)s - %(message)s',
            handlers=[
                logging.FileHandler(str(self.PATH_FOR_STORING_JSON / self.PATH_MODE / self.PATH_TO_SAVE_LOG), encoding='utf-8', mode='w'), 
                logging.StreamHandler() 
            ]
        )
        logger = logging.getLogger(self.LOGGER_NAME)
        logger.info('The game logger has been created')
        return logger
    
    def record_log(self, message: str, log_type: str) -> None:
        """Prints and writes a new log message

        Args:
            message (str): the message the user wants to convey in the log
            log_type (str): log type

        Returns:
            None: prints and writes a new log message
        """
        if log_type == 'error':
            self.game_logger.error(message)
        elif log_type == 'info':
            self.game_logger.info(message)
        elif log_type == 'warning':
            self.game_logger.warning(message)
        elif log_type == 'critical':
            self.game_logger.critical(message)
            
        return None
    
class CreateAppLogger():
    """
        Class for working with a app logger
    """
    def __init__(self):
        """
            Initialize the necessary class objects and constants
        """ 
        self.path_parser = PATHS()
        self.APPLOGGERNAME = self.path_parser.PATH_TO_FOLDER_FOR_STORING_APP_LOG
        self.PATH_TO_APP_LOG = self.path_parser.PATH_TO_APP_LOG
        self.PATH_TO_FOLDER_FOR_STORING_APP_LOG = Path(self.path_parser.PATH_TO_FOLDER_FOR_STORING_APP_LOG)
        self.app_logger = self.create_app_logger()
    
    def create_app_logger(self) -> any:
        """Receives a app logger

        Returns:
            any: returns the logger object
        """
        logging.basicConfig(
            level=logging.DEBUG,
            format='%(asctime)s - %(levelname)s - %(name)s - %(message)s',
            handlers=[
                logging.FileHandler(str(self.PATH_TO_FOLDER_FOR_STORING_APP_LOG / self.PATH_TO_APP_LOG), encoding='utf-8', mode='w'), 
                logging.StreamHandler() 
            ]
        )
        logger = logging.getLogger(self.APPLOGGERNAME)
        logger.info('The app logger has been created')
        return logger
    
    def record_log(self, message: str, log_type: str) -> None:
        """Prints and writes a new log message

        Args:
            message (str): the message the user wants to convey in the log
            log_type (str): log type

        Returns:
            None: prints and writes a new log message
        """
        if log_type == 'error':
            self.app_logger.error(message)
        elif log_type == 'info':
            self.app_logger.info(message)
        elif log_type == 'warning':
            self.app_logger.warning(message)
        elif log_type == 'critical':
            self.app_logger.critical(message)
            
        return None