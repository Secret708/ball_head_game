import logging
from pathlib import Path

from config.config import PATHS, CustomisationGame, SystemGameCustomization
from utils.paths_utils import PathsModer

class CreateGameLogger():
    """_summary_
    """
    def __init__(self):
        self.system_customization_parser = SystemGameCustomization()
        self.GAME_MODE = self.system_customization_parser.GAME_MODE
        self.paths_moder = PathsModer()
        self.paths_moder.get_path_mode(mode=self.GAME_MODE)
        self.path_parser = PATHS()
        self.customization_parser = CustomisationGame()
        self.LOGGER_NAME = self.customization_parser.LOGGER_NAME
        self.PATH_TO_SAVE_LOG = self.path_parser.PATH_TO_GAME_LOG
        self.PATH_FOR_STORING_JSON = Path(self.path_parser.PATH_TO_FOLDER_FOR_STORING_JSON)
        self.PATH_MODE = self.path_parser.PATH_MODE
        self.game_logger = self.get_logger()
        
    def get_logger(self) -> any:
        """_summary_

        Returns:
            any: _description_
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
        """_summary_

        Args:
            message (str): _description_
            log_type (str): _description_

        Returns:
            _type_: _description_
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
    """_summary_
    """
    def __init__(self):
        self.path_parser = PATHS()
        self.APPLOGGERNAME = self.path_parser.PATH_TO_FOLDER_FOR_STORING_APP_LOG
        self.PATH_TO_APP_LOG = self.path_parser.PATH_TO_APP_LOG
        self.PATH_TO_FOLDER_FOR_STORING_APP_LOG = Path(self.path_parser.PATH_TO_FOLDER_FOR_STORING_APP_LOG)
        self.app_logger = self.create_app_logger()
    
    def create_app_logger(self) -> any:
        """_summary_

        Returns:
            any: _description_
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
        """_summary_

        Args:
            message (str): _description_
            log_type (str): _description_

        Returns:
            _type_: _description_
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
    
class UpdateGame():
    def __init__(self):
        pass
    
    def get_time(self):
        pass
    
    def update_game(self):
        pass