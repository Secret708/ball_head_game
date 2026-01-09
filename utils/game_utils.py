from utils.engine_utils import EngineUtils, SeedUtils
from managers.graphics_manager import GraphicsCreator
from managers.json_manager import JsonCreator, JsonUpdater
from managers.constant_manager import ConstantsCreator

from screeninfo import get_monitors
import pygame as pg
import cv2
import time
import logging

class MainGameUtils():
    """
        Class with the main gaming utilities
    """
    def __init__(self, config, logger):
        """Initialize variables and constants used by the class to create statistics
        
        Args:
            config (Any): a class that stores objects of other classes for accessing them
            logger (Any): game logger
        """
        self.config = config
        self.logger = logger
        
        self.engine_utils = EngineUtils(self.config, self.logger)
        self.seed_utils = SeedUtils(self.config, self.logger)
        
        self.graphics_creator = GraphicsCreator(self.config, self.logger)
        self.json_creator = JsonCreator(self.config, self.logger)
        self.json_updater = JsonUpdater(self.config, self.logger)
        self.constant_creator = ConstantsCreator(self.config, self.logger)
    
    def cleanup_programm(self) -> None:
        """Clears created camera and writer objects and closes cv2

        Raises:
            RuntimeError: Returns an error if an unknown error occurred while the function was running.

        Returns:
            None: Frees up memory
        """
        try:
            if self.config.game_params.writer is not None:
                self.config.game_params.writer.release()
                self.logger.record_log(message='Closing the VideoWriter', log_type='warning')
            self.config.game_params.cap.release()
            self.logger.record_log(message='Closing the CAP', log_type='warning')
            cv2.destroyAllWindows()
            logger = logging.getLogger(self.config.customization.LOGGER_NAME)
            for handler in logger.handlers[:]:  
                handler.close()
                logger.removeHandler(handler)
            if not self.config.game_params.pygame_is_not_init:
                pg.mixer.quit()
                self.logger.record_log(message='Closing the Pygame Mixer', log_type='warning')
            return None
                
        except Exception as e:
            self.logger.record_log(message=f"Error during cleanup: {e}", log_type='error')
            raise RuntimeError(f'Failed cleaning: {e}')
        
    def create_stats_game(self) -> None:
        """Creates graphs and saves statistics to files

        Returns:
            None: Statistics are written or updated from files and graphs are created
        """
        self.engine_utils.save_engine()
        self.seed_utils.save_seed()
        self.json_creator.create_stats(self.config.game_params.level_stats)
        self.json_updater.is_new_record()
        self.constant_creator.create_constants_file()
        self.graphics_creator.columnar_balls_graphic(self.config.game_params.popped_colors)
        self.graphics_creator.columnar_color_scores_graphic(self.config.game_params.popped_colors)
        self.graphics_creator.columnar_special_balls_graphic(self.config.game_params.popped_colors)
        self.graphics_creator.heatmap_graphic(self.config.game_params.popped_colors)
        self.graphics_creator.level_graphic(self.config.game_params.data_graphic_pop)
        self.graphics_creator.pop_graphic(self.config.game_params.data_graphic_pop)
        self.graphics_creator.pop_intervals_graphic(self.config.game_params.popped_colors)
        self.graphics_creator.combo_history_graphic(self.config.game_params.popped_colors)
        self.logger.record_log(message='Statistics and graphics were made', log_type='info')
        
        return None
    
class MathGameUtils():
    """
        A class with mathematical methods for working with game logic 
    """
    def __init__(self, config):
        """Initializes required variables, constants, and class objects
        
        Args:
            config (Any): a class that stores objects of other classes for accessing them
        """
        self.config = config
        
    def get_time(self) -> None:
        """Receives new time

        Returns:
            None: overwrites game time with a new value
        """
        self.config.game_params.game_time = time.time() - self.config.game_params.start_time
        return None
    
    def get_new_weight(self, weight_element: float) -> float:
        """Gets the new weight of an element in the WEIGHTS list

        Args:
            weight_element (float): weight of an element in a list

        Returns:
            float: new weight of the element
        """
        return max(0.01, weight_element - self.config.system.WEIGHTS_INCREMENT)
    
    def new_ball_radius(self) -> int:
        """Gets a new radius for the ball

        Returns:
            int: new radius of the ball
        """
        return int(max(self.config.customization.MIN_BALL_RADIUS, self.config.customization.BALL_RADIUS - self.config.system.BALL_RADIUS_INCREMENT))
    
    def get_combo(self) -> None:
        """Gets a new combo

        Returns:
            None: rewrite the combo to a new value
        """
        if self.config.game_params.combo_counter_item >= 1:
            past_timestamp = self.config.game_params.popped_colors[self.config.game_params.combo_counter_item - 1]['timestamp']
            actual_timestamp = self.config.game_params.popped_colors[-1]['timestamp']
            if actual_timestamp - past_timestamp <= self.config.customization.COMBO_MAX_TIMESTAMP:
                self.config.game_params.combo += 1
            else:
                self.config.game_params.combo = 1
        self.config.game_params.combo_counter_item += 1
        return None
    
class GameInitializationUtils():
    """
        Initialize variables and constants used by the class to verify the 
        authenticity of constants from dataclass
    """
    def __init__(self, config, logger):
        """Initializes required constants and class objects
        
        Args:
            config (Any): a class that stores objects of other classes for accessing them
            logger (Any): game logger
        """
        self.config = config
        self.logger = logger
    
    def list_available_cameras(self, max_test=5) -> list | None:
        """Gets and returns a list of available camera indices.

        Args:
            max_test (int, optional): Number of checked indexes for cameras. Defaults to 5.

        Returns:
            list | None: Returns a list of indices of working cameras or None if there are none.
        """
        available = []
        for i in range(max_test):
            cap = cv2.VideoCapture(i)
            if cap.isOpened():
                ret, frame = cap.read()
                if ret:
                    available.append(i)
                cap.release()
            else:
                cap.release()
        self.logger.record_log(message=f'Gets all possible indices of working cameras. Indeces: {available}', log_type='info')
        return available
    
    def get_monitor_size(self) -> tuple[int, int]:
        """Gets the monitor size

        Returns:
            tuple[int, int]: Returns the width and height of the monitor screen.
        """
        monitor = get_monitors()
        self.logger.record_log(message='We get the monitors and compare the size', log_type='info')
        
        main_monitor = monitor[self.config.system.CAMERA_INDEX]
        WIDTH = main_monitor.width
        HEIGHT = main_monitor.height
        
        return WIDTH, HEIGHT