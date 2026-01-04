from config.config import GameParams, SystemGameCustomization, CustomizationGame
from utils.utils import CreateGameLogger
from utils.engine_utils import EngineUtils
from managers.graphics_manager import GraphicsCreator
from managers.json_manager import JsonCreator, JsonUpdater

from screeninfo import get_monitors
import pygame as pg
import cv2
import time

class MainGameUtils():
    """
        Class with the main gaming utilities
    """
    def __init__(self):
        """
            Initialize variables and constants used by the class to create statistics
        """
        self.params_parser = GameParams()
        self.engine_utils = EngineUtils()
        self.logger = CreateGameLogger()
        
        self.graphics_creator = GraphicsCreator()
        self.json_creator = JsonCreator()
        self.json_updater = JsonUpdater()
        
        self.CAP = self.params_parser.cap
        self.WRITER = self.params_parser.writer
        self.pygame_is_not_init = self.params_parser.pygame_is_not_init
        self.game_time = self.params_parser.game_time
        
        self.popped_colors = self.params_parser.popped_colors
        self.level_stats = self.params_parser.level_stats
        self.data_graphic_pop = self.params_parser.data_graphic_pop
    
    def cleanup_programm(self) -> None:
        """Clears created camera and writer objects and closes cv2

        Raises:
            RuntimeError: Returns an error if an unknown error occurred while the function was running.

        Returns:
            None: Frees up memory
        """
        try:
            if self.WRITER is not None:
                self.WRITER.release()
                self.logger.record_log(message='Closing the VideoWriter', log_type='warning')
            self.CAP.release()
            self.logger.record_log(message='Closing the CAP', log_type='warning')
            cv2.destroyAllWindows()
            if not self.pygame_is_not_init:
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
        self.engine_utils.save_seed()
        self.json_creator.create_stats(self.level_stats)
        self.json_updater.is_new_record()
        self.json_creator.create_json_with_game_constants()
        self.graphics_creator.columnar_balls_graphic(self.popped_colors)
        self.graphics_creator.columnar_color_scores_graphic(self.popped_colors)
        self.graphics_creator.columnar_special_balls_graphic(self.popped_colors)
        self.graphics_creator.heatmap_graphic(self.popped_colors)
        self.graphics_creator.level_graphic(self.data_graphic_pop)
        self.graphics_creator.pop_graphic(self.data_graphic_pop)
        self.graphics_creator.pop_intervals_graphic(self.popped_colors)
        self.logger.record_log(message='Statistics and graphics were made', log_type='info')
        
        return None
    
class MathGameUtils():
    """
        A class with mathematical methods for working with game logic 
    """
    def __init__(self):
        """
            Initializes required variables, constants, and class objects
        """
        self.params_parser = GameParams()
        self.system_parser = SystemGameCustomization()
        self.customization_parser = CustomizationGame()
        
        self.start_time = self.params_parser.start_time
        self.popped_colors = self.params_parser.popped_colors
        self.combo_counter_item = self.params_parser.combo_counter_item
        self.combo = self.params_parser.combo
        
        self.WEIGHTS_INCREMENT = self.system_parser.WEIGHTS_INCREMENT
        self.MIN_BALL_RADIUS = self.customization_parser.MIN_BALL_RADIUS
        self.BALL_RADIUS = self.customization_parser.BALL_RADIUS
        self.BALL_RADIUS_INCREMENT = self.system_parser.BALL_RADIUS_INCREMENT
        self.COMBO_MAX_TIMESTAMP = self.customization_parser.COMBO_MAX_TIMESTAMP
        
    def get_time(self) -> None:
        """Receives new time

        Returns:
            None: overwrites game time with a new value
        """
        self.params_parser.game_time = time.time() - self.start_time
        return None
    
    def get_new_weight(self, weight_element: float) -> float:
        """Gets the new weight of an element in the WEIGHTS list

        Args:
            weight_element (float): weight of an element in a list

        Returns:
            float: new weight of the element
        """
        return max(0.01, weight_element - self.WEIGHTS_INCREMENT)
    
    def new_ball_radius(self) -> int:
        """Gets a new radius for the ball

        Returns:
            int: new radius of the ball
        """
        return int(max(self.MIN_BALL_RADIUS, self.BALL_RADIUS - self.BALL_RADIUS_INCREMENT))
    
    def get_combo(self) -> None:
        """Gets a new combo

        Returns:
            None: rewrite the combo to a new value
        """
        if self.combo_counter_item >= 1:
            past_timestamp = self.popped_colors[self.combo_counter_item - 1]['timestamp']
            actual_timestamp = self.popped_colors[-1]['timestamp']
            if actual_timestamp - past_timestamp <= self.COMBO_MAX_TIMESTAMP:
                self.combo += 1
            else:
                self.combo = 1
        self.combo_counter_item += 1
        return None
    
class GameInitializationUtils():
    """
        Initialize variables and constants used by the class to verify the 
        authenticity of constants from dataclass
    """
    def __init__(self):
        """
            Initializes required constants and class objects
        """
        self.logger = CreateGameLogger()
        self.system_parser = SystemGameCustomization()
        
        self.CAMERA_INDEX = self.system_parser.CAMERA_INDEX
    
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
        
        main_monitor = monitor[self.CAMERA_INDEX]
        WIDTH = main_monitor.width
        HEIGHT = main_monitor.height
        
        return WIDTH, HEIGHT