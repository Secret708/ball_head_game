import logging
import cv2
from pathlib import Path
import numpy as np
class CreateGameLogger():
    """
        Class for working with a game logger
    """
    def __init__(self, config):
        """Initialize the necessary class objects and constants
            
        Args:
            config (Any): a class that stores objects of other classes for accessing them
        """
        self.config = config
        
        self.LOGGER_NAME = self.config.customization.LOGGER_NAME
        self.PATH_TO_SAVE_LOG = self.config.paths.PATH_TO_GAME_LOG
        self.PATH_FOR_STORING_JSON = Path(self.config.paths.PATH_TO_FOLDER_FOR_STORING_JSON)
        self.PATH_MODE = self.config.paths.PATH_MODE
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
            self.game_logger.critical(message, exc_info=True)
            
        return None
    
class CreateAppLogger():
    """
        Class for working with a app logger
    """
    def __init__(self, config):
        """Initialize the necessary class objects and constants
        
        Args:
            config (Any): a class that stores objects of other classes for accessing them
        """ 
        self.config = config
        
        self.APPLOGGERNAME = self.config.paths.PATH_TO_FOLDER_FOR_STORING_APP_LOG
        self.PATH_TO_APP_LOG = self.config.paths.PATH_TO_APP_LOG
        self.PATH_TO_FOLDER_FOR_STORING_APP_LOG = Path(self.config.paths.PATH_TO_FOLDER_FOR_STORING_APP_LOG)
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
            self.app_logger.critical(message, exc_info=True)
            
        return None
    
class CameraUtils():
    """
        Camera setup and writer class for OpenCV
    """
    def __init__(self, config, logger):
        """Initializes paths, variables, and creates class objects
        
        Args:
            config (Any): a class that stores objects of other classes for accessing them
            logger (Any): game logger
        """
        self.config = config
        self.logger = logger

        self.FOURCC = cv2.VideoWriter_fourcc(*'mp4v')
        self.fps = 0

        self.path_to_output_video = str(Path(self.config.paths.PATH_TO_FOLDER_FOR_STORING_JSON) / self.config.paths.PATH_MODE / self.config.paths.PATH_TO_OUTPUT_VIDEO)
        
    def get_camera(self) -> None:
        """Gets the camera using opencv

        Raises:
            RuntimeError: failed to open camera (invalid CAMERA INDEX)
            RuntimeError: unknown errors

        Returns:
            None: writes the camera to a variable and configures it
        """
        try:
            self.config.game_params.cap = cv2.VideoCapture(self.config.system.CAMERA_INDEX)
            
            if not self.config.preloading.IS_RECORD_VIDEO:
                self.config.game_params.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.config.system.FRAME_WIDTH)
                self.config.game_params.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.config.system.FRAME_HEIGHT)
            
            if not self.config.game_params.cap.isOpened():
                self.logger.record_log(message='Unable to open the camera. You may have specified an incorrect CAMERA_INDEX or the program could not find it', log_type='error')
                raise RuntimeError('Cannot open camera')
            
            self.fps = self.config.game_params.cap.get(cv2.CAP_PROP_FPS)
            if self.fps <= 0:
                self.fps = 20.0
            return None
        
        except Exception as e:
            self.logger.record_log(message=f'An unexpected error has occurred: {e}', log_type='error')
            raise RuntimeError('The camera was not open')
            
    def get_writer(self, frame: np.ndarray) -> bool:
        """Gets the writer using opencv and writes it to a variable

        Args:
            frame (np.ndarray): image data array from opencv

        Raises:
            RuntimeError: unknown errors

        Returns:
            bool: returns True if the writer was successfully created and returns False if it failed to create
        """
        try:
            if self.config.game_params.writer is None and self.config.preloading.IS_RECORD_VIDEO:
                h, w = frame.shape[:2]
                self.fps = self.config.game_params.cap.get(cv2.CAP_PROP_FPS) or 20.0
                self.config.game_params.writer = cv2.VideoWriter(
                    self.path_to_output_video,
                    self.FOURCC,
                    self.fps,
                    (w, h),
                    isColor=True
                )
                return True
            
            else:
                return False
            
        except Exception as e:
            self.logger.record_log(message=f'An unexpected error has occurred: {e}', log_type='error')
            raise RuntimeError('The writer was not open')