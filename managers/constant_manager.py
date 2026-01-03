from config.config import PATHS, CustomizationGame, SystemGameCustomization, Preloading
from utils.utils import CreateGameLogger

from pathlib import Path
import json

class ConstantsLoader():
    """
        Class for loading all constants from a file
    """
    def __init__(self):
        """
            Initialize all necessary paths and data classes from config
        """
        self.logger = CreateGameLogger()
        self.paths_parser = PATHS()
        self.system_parser = SystemGameCustomization()
        self.customization_parser = CustomizationGame()
        self.preloading_parser = Preloading()
        
        self.GAME_DATA_DIR = Path(self.paths_parser.PATH_TO_FOLDER_FOR_STORING_JSON)
        self.PATH_MODE = self.paths_parser.PATH_MODE
        self.PATH_TO_SAVE_GAME_CONSTANTS = self.paths_parser.PATH_TO_SAVE_GAME_CONSTANTS
        
        self.path_to_constant_file = self.GAME_DATA_DIR / self.PATH_MODE / self.PATH_TO_SAVE_GAME_CONSTANTS
    
    def load_constants(self) -> None:
        """Loading constants for different data classes

        Raises:
            RuntimeError: unknown error

        Returns:
            None: loading constants
        """
        try:
            if self.path_to_constant_file.exists():
                constant_data = json.loads(self.path_to_constant_file.read_text(encoding='utf-8'))
                self._load_paths(constant_data)
                self.logger.record_log(message='All paths loaded successfully', log_type='info')
                self._load_customization(constant_data)
                self.logger.record_log(message='All customization constants are loaded', log_type='info')
                self._load_system_customization(constant_data)
                self.logger.record_log(message='All system customization constants are loaded', log_type='info')
                self._load_preloading(constant_data)
                self.logger.record_log(message='All preloading constants are loaded', log_type='info')
            else:
                self.logger.record_log(message='Unable to find path to file with constants', log_type='warning')
            return None
        except Exception as e:
            self.logger.record_log(message=f'An unknown error occurred: {e}', log_type='error')
            raise RuntimeError(f'An unknown error occurred: {e}')
                    
    def _load_paths(self, constant_data: dict={}) -> None:
        """Helper function that loads path constants

        Args:
            constant_data (dict, optional): dictionary with all constant values ​​from 
            the file. Defaults to {}.

        Returns:
            None: loads path constants
        """
        self.paths_parser.PATH_TO_OUTPUT_VIDEO = constant_data.get('PATH_TO_OUTPUT_VIDEO', {}).get('in_your_game', 'output_video_game.mp4')
        self.paths_parser.PATH_TO_AUDIO_BALLON_FILE = constant_data.get('PATH_TO_AUDIO_BALLON_FILE', {}).get('in_your_game', 'ballon_boom.mp3')
        self.paths_parser.PATH_TO_AUDIO_LEVEL_UP_FILE = constant_data.get('PATH_TO_AUDIO_LEVEL_UP_FILE', {}).get('in_your_game', 'level_up_sound.mp3')
        self.paths_parser.PATH_TO_AUDIO_BOOM_BOMB_FILE = constant_data.get('PATH_TO_AUDIO_BOOM_BOMB_FILE', {}).get('in_your_game', 'ballon_bomb_boom.mp3')
        self.paths_parser.PATH_TO_FOLDER_FOR_STORING_JSON = constant_data.get('PATH_TO_FOLDER_FOR_STORING_JSON', {}).get('in_your_game', 'game_logs')
        self.paths_parser.PATH_TO_FOLDER_FOR_STORING_APP_LOG = constant_data.get('PATH_TO_FOLDER_FOR_STORING_APP_LOG', {}).get('in_your_game', 'app_logs')
        self.paths_parser.PATH_TO_FOLDER_FOR_STORING_SOUNDS = constant_data.get('PATH_TO_FOLDER_FOR_STORING_SOUNDS', {}).get('in_your_game', 'sounds')
        self.paths_parser.PATH_TO_APP_LOG = constant_data.get('PATH_TO_APP_LOG', {}).get('in_your_game', 'app.log')
        self.paths_parser.PATH_TO_GAME_LOG = constant_data.get('PATH_TO_GAME_LOG', {}).get('in_your_game', 'game.log')
        self.paths_parser.PATH_TO_FOLDER_FOR_STORING_GRAPHICS = constant_data.get('PATH_TO_FOLDER_FOR_STORING_GRAPHICS', {}).get('in_your_game', 'graphics')
        self.paths_parser.PATHS_FOR_STORING_GAME_MODES_STATS = constant_data.get('PATHS_FOR_STORING_GAME_MODES_STATS', {}).get('in_your_game', ['multiplayer_mode', 'singleplayer_mode', 'time_mode'])
        self.paths_parser.PATH_TO_SAVE_GAME_STATS = constant_data.get('PATH_TO_SAVE_GAME_STATS', {}).get('in_your_game', 'stats_game.json')
        self.paths_parser.PATH_TO_SAVE_RECORD_STATS = constant_data.get('PATH_TO_SAVE_RECORD_STATS', {}).get('in_your_game', 'record_stats.json')
        self.paths_parser.PATH_TO_SAVE_GAME_CONSTANTS = constant_data.get('PATH_TO_SAVE_GAME_CONSTANTS', {}).get('in_your_game', 'game_constants.json')
        self.paths_parser.PATH_TO_SAVE_POP_GRAPHIC = constant_data.get('PATH_TO_SAVE_POP_GRAPHIC', {}).get('in_your_game', 'score_vs_time.png')
        self.paths_parser.PATH_TO_SAVE_LEVEL_GRAPHIC = constant_data.get('PATH_TO_SAVE_LEVEL_GRAPHIC', {}).get('in_your_game', 'level_vs_time.png')
        self.paths_parser.PATH_TO_SAVE_COLUMNAR_BALLS_GRAPHIC = constant_data.get('PATH_TO_SAVE_COLUMNAR_BALLS_GRAPHIC', {}).get('in_your_game', 'columnar_balls_graphic.png')
        self.paths_parser.PATH_TO_SAVE_SPECIAL_COLUMNAR_BALLS_GRAPHIC = constant_data.get('PATH_TO_SAVE_SPECIAL_COLUMNAR_BALLS_GRAPHIC', {}).get('in_your_game', 'special_columnar_balls_graphic.png')
        self.paths_parser.PATH_TO_SAVE_COLUMNAR_COLOR_SCORES_GRAPHIC = constant_data.get('PATH_TO_SAVE_COLUMNAR_COLOR_SCORES_GRAPHIC', {}).get('in_your_game', 'points_by_color.png')
        self.paths_parser.PATH_TO_SAVE_POP_INTERVALS = constant_data.get('PATH_TO_SAVE_POP_INTERVALS', {}).get('in_your_game', 'pop_intervals.png')
        self.paths_parser.PATH_TO_SAVE_LEVEL_STATS = constant_data.get('PATH_TO_SAVE_LEVEL_STATS', {}).get('in_your_game', 'level_stats.json')
        self.paths_parser.PATH_TO_SAVE_HEATMAP = constant_data.get('PATH_TO_SAVE_HEATMAP', {}).get('in_your_game', 'pop_heatmap.png')
        self.paths_parser.PATH_TO_SAVE_RECORD_TIME_MODE = constant_data.get('PATH_TO_SAVE_RECORD_TIME_MODE', {}).get('in_your_game', 'time_mode_record.json')
        self.paths_parser.PATH_TO_SAVE_RECORD_MULTIPLAYER_MODE = constant_data.get('PATH_TO_SAVE_RECORD_MULTIPLAYER_MODE', {}).get('in_your_game', 'multiplayer_mode_record.json')
        self.paths_parser.PATH_TO_SAVE_NUMPY_ENGINE = constant_data.get('PATH_TO_SAVE_NUMPY_ENGINE', {}).get('in_your_game', 'engine.pkl')
        self.paths_parser.PATH_TO_SAVE_NUMPY_SEED = constant_data.get('PATH_TO_SAVE_NUMPY_SEED', {}).get('in_your_game', 'seed.txt')
        self.paths_parser.PATH_TO_SAVE_COMBO_HISTORY = constant_data.get('PATH_TO_SAVE_COMBO_HISTORY', {}).get('in_your_game', 'combo_history.png')
        
        return None
    
    def _load_customization(self, constants_data: dict={}) -> None:
        """Helper function that loads customization constants

        Args:
            constants_data (dict): dictionary with all constant values ​​from 
            the file. Defaults to {}.

        Returns:
            None: loads customization constants
        """
        self.customization_parser.LOGGER_NAME = constants_data.get('LOGGER_NAME', {}).get('in_your_game', 'GAME_LOG')
        self.customization_parser.MONITOR_NAME = constants_data.get('MONITOR_NAME', {}).get('in_your_game', 'BALL GAME')
        self.customization_parser.THICKNESS_LINE = constants_data.get('THICKNESS_LINE', {}).get('in_your_game', 2)
        self.customization_parser.BALL_RADIUS = constants_data.get('BALL_RADIUS', {}).get('in_your_game', 100)
        self.customization_parser.MIN_BALL_RADIUS = constants_data.get('MIN_BALL_RADIUS', {}).get('in_your_game', 30)
        self.customization_parser.THICKNESS_TEXT = constants_data.get('THICKNESS_TEXT', {}).get('in_your_game', 4)
        self.customization_parser.TEXT_SIZE = constants_data.get('TEXT_SIZE', {}).get('in_your_game', 1.2)
        self.customization_parser.TOTAL_SCORE_POSITION = constants_data.get('TOTAL_SCORE_POSITION', {}).get('in_your_game', (110, 30))
        self.customization_parser.TIME_POSITION = constants_data.get('TIME_POSITION', {}).get('in_your_game', (10, 70))
        self.customization_parser.SCORE_LEVEL_POSITION = constants_data.get('SCORE_LEVEL_POSITION', {}).get('in_your_game', (10, 110))
        self.customization_parser.BOOSTER_POSITION = constants_data.get('BOOSTER_POSITION', {}).get('in_your_game', (10, 150))
        self.customization_parser.COMBO_TEXT_POSITION = constants_data.get('COMBO_TEXT_POSITION', {}).get('in_your_game', (10, 190))
        self.customization_parser.HITBOX_PERCENTAGES = constants_data.get('HITBOX_PERCENTAGES', {}).get('in_your_game', 0.2)
        self.customization_parser.WEIGHTS = constants_data.get('WEIGHTS', {}).get('in_your_game', [0.21645, 0.12987, 0.21645, 0.06494, 0.21645, 0.00433, 0.06494, 0.04329, 0.04329])
        self.customization_parser.COMBO_MAX_TIMESTAMP = constants_data.get('COMBO_MAX_TIMESTAMP', {}).get('in_your_game', 1.0)
        self.customization_parser.VOLUME = constants_data.get('VOLUME', {}).get('in_your_game', 0.3)
        self.customization_parser.COLORS_TO_SCORE = constants_data.get('COLORS_TO_SCORE', {}).get('in_your_game', [1, 2, 1, 3, 5, 10, 'dead', '2X', '3X'])
        
        return None
    
    def _load_system_customization(self, constant_data: dict={}) -> None:
        """Helper function that loads system customization constants

        Args:
            constant_data (dict): dictionary with all constant values ​​from 
            the file. Defaults to {}.

        Returns:
            None: loads system customization constants
        """
        self.system_parser.GAME_MODE = constant_data.get('GAME_MODE', {}).get('in_your_game', 'singleplayer')
        self.system_parser.MAX_TEST = constant_data.get('MAX_TEST', {}).get('in_your_game', 5)
        self.system_parser.CAMERA_INDEX = constant_data.get('CAMERA_INDEX', {}).get('in_your_game', 0)
        self.system_parser.FRAME_WIDTH = constant_data.get('FRAME_WIDTH', {}).get('in_your_game', 1280)
        self.system_parser.FRAME_HEIGHT = constant_data.get('FRAME_HEIGHT', {}).get('in_your_game', 720)
        self.system_parser.TRACKING_RANGE = constant_data.get('TRACKING_RANGE', {}).get('in_your_game', 1)
        self.system_parser.MIN_DETECTION_CONFIDENCE = constant_data.get('MIN_DETECTION_CONFIDENCE', {}).get('in_your_game', 0.6)
        self.system_parser.BALL_SPAWN_COOLDOWN = constant_data.get('BALL_SPAWN_COOLDOWN', {}).get('in_your_game', 1)
        self.system_parser.BALL_RADIUS_INCREMENT = constant_data.get('BALL_RADIUS_INCREMENT', {}).get('in_your_game', 5)
        self.system_parser.GENERATION_ATTEMPS = constant_data.get('GENERATION_ATTEMPS', {}).get('in_your_game', 100)
        self.system_parser.POINTS_PER_LEVEL = constant_data.get('POINTS_PER_LEVEL', {}).get('in_your_game', 30)
        self.system_parser.LEVEL_UP_INCREMENT = constant_data.get('LEVEL_UP_INCREMENT', {}).get('in_your_game', 10)
        self.system_parser.WEIGHTS_INCREMENT = constant_data.get('WEIGHTS_INCREMENT', {}).get('in_your_game', 0.1)
        self.system_parser.MULTIPLIER_TIME_FOR_END = constant_data.get('MULTIPLIER_TIME_FOR_END', {}).get('in_your_game', 10)
        self.system_parser.TIME_FOR_END_GAME = constant_data.get('TIME_FOR_END_GAME', {}).get('in_your_game', 60)
        self.system_parser.MAX_FACES_IN_MULTIPLAYER = constant_data.get('MAX_FACES_IN_MULTIPLAYER', {}).get('in_your_game', 3)
        self.system_parser.SEED = constant_data.get('SEED', {}).get('in_your_game', 42)
        
        return None
    
    def _load_preloading(self, constants_data: dict={}) -> None:
        """Helper function that loads constants preloading

        Args:
            constants_data (dict): dictionary with all constant values ​​from 
            the file. Defaults to {}.

        Returns:
            None: loads preloading constants
        """
        self.preloading_parser.IS_RECORD_VIDEO = constants_data.get('IS_RECORD_VIDEO', {}).get('in_your_game', False)
        self.preloading_parser.IS_LOAD_DATA_FOR_GAME = constants_data.get('IS_LOAD_DATA_FOR_GAME', {}).get('in_your_game', False)
        self.preloading_parser.IS_LOAD_NUMPY_ENGINE = constants_data.get('IS_LOAD_NUMPY_ENGINE', {}).get('in_your_game', False)
        self.preloading_parser.IS_LOAD_SEED = constants_data.get('IS_LOAD_SEED', {}).get('in_your_game', False)
        self.preloading_parser.IS_LOAD_CONSTANTS = constants_data.get('IS_LOAD_CONSTANTS', {}).get('in_your_game', False)
        
        return None
        
class ConstantsCreator():
    """
        A class that creates a file with constant values
    """
    def __init__(self):
        """
            Initialize the required paths and dataclass objects from config
        """
        self.logger = CreateGameLogger()
        self.paths_parser = PATHS()
        self.system_parser = SystemGameCustomization()
        self.customization_parser = CustomizationGame()
        self.preloading_parser = Preloading()
        
        self.GAME_DATA_DIR = Path(self.paths_parser.PATH_TO_FOLDER_FOR_STORING_JSON)
        self.PATH_MODE = self.paths_parser.PATH_MODE
        self.PATH_TO_SAVE_GAME_CONSTANTS = self.paths_parser.PATH_TO_SAVE_GAME_CONSTANTS
        
        self.path_to_constant_file = self.GAME_DATA_DIR / self.PATH_MODE / self.PATH_TO_SAVE_GAME_CONSTANTS
    
    def create_constants_file(self) -> None:
        """Save the values of all constants used in the game
        
        Returns:
            None: Records and saves all the constants used in the game to a file
        """
        constant_data = self._get_constants_data()     
        self.path_to_constant_file.write_text(json.dumps(constant_data, ensure_ascii=False, indent=4), encoding='utf-8')
        
        return None
    
    def _get_constants_data(self) -> dict:
        """Helper function for getting the entire list of constants

        Returns:
            dict: dictionary with constants and their values ​​and descriptions
        """
        constants_data = {
            'PATH_MODE': {
                'type': 'str',
                'default': 'multiplayer_mode or singleplayer_mode or time_mode',
                'in_your_game': self.paths_parser.PATH_MODE,
                'description': 'A constant that determines the game type depending on GAME_MODE'
            },
            'PATH_TO_OUTPUT_VIDEO': {
                'type': 'str',
                'default': 'output_video_game.mp4',
                'in_your_game': self.paths_parser.PATH_TO_OUTPUT_VIDEO,
                'description': 'Path to save the video recording that will be made while you are playing the game'
            },
            'PATH_TO_AUDIO_BALLON_FILE': {
                'type': 'str',
                'default': 'ballon_boom.mp3',
                'in_your_game': self.paths_parser.PATH_TO_AUDIO_BALLON_FILE,
                'description': 'The path to the sound of a popping balloon'
            },
            'PATH_TO_AUDIO_LEVEL_UP_FILE': {
                'type': 'str',
                'default': 'level_up_sound.mp3',
                'in_your_game': self.paths_parser.PATH_TO_AUDIO_LEVEL_UP_FILE,
                'description': 'The path to the level-up sound'
            },
            'PATH_TO_AUDIO_BOOM_BOMB_FILE': {
                'type': 'str',
                'default': 'ballon_bomb_boom.mp3',
                'in_your_game': self.paths_parser.PATH_TO_AUDIO_BOOM_BOMB_FILE,
                'description': 'The Path to the Sound of a Black Ball (Bomb) Exploding'
            },
            'PATH_TO_FOLDER_FOR_STORING_JSON': {
                'type': 'str',
                'default': 'game_logs',
                'in_your_game': self.paths_parser.PATH_TO_FOLDER_FOR_STORING_JSON,
                'description': 'Folder for storing statistics, saved games, records, and logs' 
            },
            'PATH_TO_FOLDER_FOR_STORING_APP_LOG': {
                'type': 'str',
                'default': 'app_logs',
                'in_your_game': self.paths_parser.PATH_TO_FOLDER_FOR_STORING_APP_LOG,
                'description': 'Folder for storing application logs'
            },
            'PATH_TO_FOLDER_FOR_STORING_SOUNDS': {
                'type': 'str',
                'default': 'sounds',
                'in_your_game': self.paths_parser.PATH_TO_FOLDER_FOR_STORING_SOUNDS,
                'description': 'The folder where game sounds are stored'
            },
            'PATH_TO_APP_LOG': {
                'type': 'str',
                'default': 'app.log',
                'in_your_game': self.paths_parser.PATH_TO_APP_LOG,
                'description': 'A file that stores the application log'
            },
            'PATH_TO_GAME_LOG': {
                'type': 'str',
                'default': 'game.log',
                'in_your_game': self.paths_parser.PATH_TO_GAME_LOG,
                'description': 'File storing the game log'
            },
            'PATH_TO_FOLDER_FOR_STORING_GRAPHICS': {
                'type': 'str',
                'default': 'graphics',
                'in_your_game': self.paths_parser.PATH_TO_FOLDER_FOR_STORING_GRAPHICS,
                'description': 'Folder for storing graphs'
            },
            'PATHS_FOR_STORING_GAME_MODES_STATS': {
                'type': 'list[str]',
                'default': ['multiplayer_mode', 'singleplayer_mode', 'time_mode'],
                'in_your_game': self.paths_parser.PATHS_FOR_STORING_GAME_MODES_STATS,
                'description': 'Folders for storing GAME_MODE data'
            },
            'PATH_TO_SAVE_GAME_STATS': {
                'type': 'str',
                'default': 'stats_game.json',
                'in_your_game': self.paths_parser.PATH_TO_SAVE_GAME_STATS,
                'description': 'The file path for recording statistics of the last game'
            },
            'PATH_TO_SAVE_RECORD_STATS': {
                'type': 'str',
                'default': 'record_stats.json',
                'in_your_game': self.paths_parser.PATH_TO_SAVE_RECORD_STATS,
                'description': 'Path to the file for recording the statistics of a record-breaking game in singleplayer'
            },
            'PATH_TO_SAVE_GAME_CONSTANTS': {
                'type': 'str',
                'default': 'game_constants.json',
                'in_your_game': self.PATH_TO_SAVE_GAME_CONSTANTS,
                'description': 'Path to the file that contains the game constants used in the last game'
            },
            'PATH_TO_SAVE_POP_GRAPHIC': {
                'type': 'str',
                'default': 'score_vs_time.png',
                'in_your_game': self.paths_parser.PATH_TO_SAVE_POP_GRAPHIC,
                'description': 'Path to a graph showing the growth of points over time'
            },
            'PATH_TO_SAVE_LEVEL_GRAPHIC': {
                'type': 'str',
                'default': 'level_vs_time.png',
                'in_your_game': self.paths_parser.PATH_TO_SAVE_LEVEL_GRAPHIC,
                'description': 'Path to a graph showing the level growth over time'
            },
            'PATH_TO_SAVE_COLUMNAR_BALLS_GRAPHIC': {
                'type': 'str',
                'default': 'columnar_balls_graphic.png',
                'in_your_game': self.paths_parser.PATH_TO_SAVE_COLUMNAR_BALLS_GRAPHIC,
                'description': 'Path to a bar chart showing how many balloons of different colors (regular) were popped'
            },
            'PATH_TO_SAVE_SPECIAL_COLUMNAR_BALLS_GRAPHIC': {
                'type': 'str',
                'default': 'special_columnar_balls_graphic.png',
                'in_your_game': self.paths_parser.PATH_TO_SAVE_SPECIAL_COLUMNAR_BALLS_GRAPHIC,
                'description': 'The path to the bar chart shows how many balloons of different colors were popped (special ones)'
            },
            'PATH_TO_SAVE_COLUMNAR_COLOR_SCORES_GRAPHIC': {
                'type': 'str',
                'default': 'points_by_color.png',
                'in_your_game': self.paths_parser.PATH_TO_SAVE_COLUMNAR_COLOR_SCORES_GRAPHIC,
                'description': 'Path to a bar chart showing how many points each type of ball was worth'
            },
            'PATH_TO_SAVE_POP_INTERVALS': {
                'type': 'str',
                'default': 'pop_intervals.png',
                'in_your_game': self.paths_parser.PATH_TO_SAVE_POP_INTERVALS,
                'description': 'The path to the graph showing the intervals between balloon bursts'
            },
            'PATH_TO_SAVE_HEATMAP': {
                'type': 'str',
                'default': 'pop_heatmap.png',
                'in_your_game': self.paths_parser.PATH_TO_SAVE_HEATMAP,
                'description': 'Path to the file where the balls were spawned'
            },
            'PATH_TO_SAVE_RECORD_TIME_MODE': {
                'type': 'str',
                'default': 'time_mode_record.json',
                'in_your_game': self.paths_parser.PATH_TO_SAVE_RECORD_TIME_MODE,
                'description': 'Path to the file with the record in time_mode'
            },
            'PATH_TO_SAVE_RECORD_MULTIPLAYER_MODE': {
                'type': 'str',
                'default': 'multiplayer_mode_record.json',
                'in_your_game': self.paths_parser.PATH_TO_SAVE_RECORD_MULTIPLAYER_MODE,
                'description': 'Path to the file with the record in multiplayer_mode'
            },
            'PATH_TO_SAVE_NUMPY_ENGINE': {
                'type': 'str',
                'default': 'engine.pkl',
                'in_your_game': self.paths_parser.PATH_TO_SAVE_NUMPY_ENGINE,
                'description': 'Path to the state file for the NumPy engine'
            },
            'PATH_TO_SAVE_NUMPY_SEED': {
                'type': 'str',
                'default': 'seed.txt',
                'in_your_game': self.paths_parser.PATH_TO_SAVE_NUMPY_SEED,
                'description': 'Path to the seed file for the NumPy engine'
            },
            'PATH_TO_SAVE_COMBO_HISTORY': {
                'type': 'str',
                'default': 'combo_history.png',
                'in_your_game': self.paths_parser.PATH_TO_SAVE_COMBO_HISTORY,
                'description': 'Path to a chart showing the history of the rise and fall of a combo series'
            },
            'LOGGER_NAME': {
                'type': 'str',
                'default': 'GAME_LOG',
                'in_your_game': self.customization_parser.LOGGER_NAME,
                'description': 'Name for the game logger'
            },
            'MONITOR_NAME': {
                'type': 'str',
                'default': 'BALL GAME',
                'in_your_game': self.customization_parser.MONITOR_NAME,
                'description': 'Name for the monitor in the game'
            },
            'THICKNESS_LINE': {
                'type': 'int',
                'default': 2,
                'in_your_game': self.customization_parser.THICKNESS_LINE,
                'description': "The thickness of the face's hitbox line"
            },
            'BALL_RADIUS': {
                'type': 'int',
                'default': 100,
                'in_your_game': self.customization_parser.BALL_RADIUS,
                'description': 'Responsible for the size of the ball'
            },
            'MIN_BALL_RADIUS': {
                'type': 'int',
                'default': 30,
                'in_your_game': self.customization_parser.MIN_BALL_RADIUS,
                'description': 'The minimum radius of a ball that can be achieved in the game'
            },
            'THICKNESS_TEXT': {
                'type': 'int',
                'default': 4,
                'in_your_game': self.customization_parser.THICKNESS_TEXT,
                'description': 'The thickness of the text displayed on a single frame'
            },
            'TOTAL_SCORE_POSITION': {
                'type': 'tuple[int, int]',
                'default': (10, 30),
                'in_your_game': self.customization_parser.TOTAL_SCORE_POSITION,
                'description': 'Sets the position for the total_score field'
            },
            'TIME_POSITION': {
                'type': 'tuple[int, int]',
                'default': (10, 70),
                'in_your_game': self.customization_parser.TIME_POSITION,
                'description': 'Sets the position for the time field'
            },
            'SCORE_LEVEL_POSITION': {
                'type': 'tuple[int, int]',
                'default': (10, 110),
                'in_your_game': self.customization_parser.SCORE_LEVEL_POSITION,
                'description': 'Sets the position for the level field'
            },
            'BOOSTER_POSITION': {
                'type': 'tuple[int, int]',
                'default': (10, 150),
                'in_your_game': self.customization_parser.BOOSTER_POSITION,
                'description': 'Sets the position for the BOOST field'
            },
            'COMBO_TEXT_POSITION': {
                'type': 'tuple[int, int]',
                'default': (10, 190),
                'in_your_game': self.customization_parser.COMBO_TEXT_POSITION,
                'description': 'Sets the position for the COMBO field'
            },
            'HITBOX_PERCENTAGES': {
                'type': 'float',
                'default': 0.2,
                'in_your_game': self.customization_parser.HITBOX_PERCENTAGES,
                'description': 'The percentage by which the face will be reduced'
            },
            'WEIGHTS': {
                'type': 'list[float]',
                'default': [0.21645, 0.12987, 0.21645, 0.06494, 0.21645, 0.00433, 0.06494, 0.04329, 0.04329],
                'in_your_game': self.customization_parser.WEIGHTS,
                'description': 'It is used to set the odds of a certain color ball falling out.'
            },
            'COMBO_MAX_TIMESTAMP': {
                'type': 'float',
                'default': 1.0,
                'in_your_game': self.customization_parser.COMBO_MAX_TIMESTAMP,
                'description': 'Maximum time to refresh combo series by 1'
            },
            'VOLUME': {
                'type': 'float',
                'default': 0.3,
                'in_your_game': self.customization_parser.VOLUME,
                'description': 'Sets the sound for playing music'
            },
            'COLORS_TO_SCORE': {
                'type': 'list[int | str]',
                'default': [1, 2, 1, 3, 5, 10, 'dead', '2X', '3X'],
                'in_your_game': self.customization_parser.COLORS_TO_SCORE,
                'description': 'Defines the score value or special effect associated with each ball type in the game'
            },
            'GAME_MODE': {
                'type': 'str',
                'default': 'singleplayer',
                'in_your_game': self.system_parser.GAME_MODE,
                'description': 'Game mode: singleplayer or multiplayer'
            },
            'MAX_TEST': {
                'type': 'int',
                'default': 5,
                'in_your_game': self.system_parser.MAX_TEST,
                'description': 'maximum number of camera checks to find indices'
            },
            'CAMERA_INDEX': {
                'type': 'int',
                'default': 0,
                'in_your_game': self.system_parser.CAMERA_INDEX,
                'description': 'It shows which monitor to use for video recording'
            },
            'FRAME_WIDTH': {
                'type': 'int',
                'default': 1200,
                'in_your_game': self.system_parser.FRAME_WIDTH,
                'description': 'Used together with FRAME_HEIGHT to set the size of the camera'
            },
            'FRAME_HEIGHT': {
                'type': 'int',
                'default': 700,
                'in_your_game': self.system_parser.FRAME_HEIGHT,
                'description': 'Used together with FRAME_WIDTH to set the size of the camera'
            },
            'TRACKING_RANGE': {
                'type': 'int',
                'default': 1,
                'in_your_game': self.system_parser.TRACKING_RANGE,
                'description': 'Face detection range (0 - close, 1 - far)'
            },
            'MIN_DETECTION_CONFIDENCE': {
                'type': 'float',
                'default': 0.6,
                'in_your_game': self.system_parser.MIN_DETECTION_CONFIDENCE,
                'description': 'The minimum confidence threshold for facial recognition'
            },
            'BALL_SPAWN_COOLDOWN': {
                'type': 'int',
                'default': 1,
                'in_your_game': self.system_parser.BALL_SPAWN_COOLDOWN,
                'description': 'A small delay between the spawning of the balls'
            },
            'BALL_RADIUS_INCREMENT': {
                'type': 'int',
                'default': 5,
                'in_your_game': self.system_parser.BALL_RADIUS_INCREMENT,
                'description': 'a number indicating how much to decrease BALL_RADIUS'
            },
            'GENERATION_ATTEMPS': {
                'type': 'int',
                'default': 100,
                'in_your_game': self.system_parser.GENERATION_ATTEMPS,
                'description': 'The number of attempts to successfully generate a ball'
            },
            'POINTS_PER_LEVEL': {
                'type': 'int',
                'default': 30,
                'in_your_game': self.system_parser.POINTS_PER_LEVEL,
                'description': 'The number of points to reach a new level'
            },
            'LEVEL_UP_INCREMENT': {
                'type': 'int',
                'default': 15,
                'in_your_game': self.system_parser.LEVEL_UP_INCREMENT,
                'description': 'Makes it more difficult to progress to each new level by adding a certain number of points to the POINTS_PER_LEVEL constant'
            },
            'WEIGHTS_INCREMENT': {
                'type': 'float',
                'default': 0.1,
                'in_your_game': self.system_parser.WEIGHTS_INCREMENT,
                'description': 'A number indicating how much each item in the WEIGHTS list should be reduced'
            },
            'MULTIPLIER_TIME_FOR_END': {
                'type': 'int',
                'default': 10,
                'in_your_game': self.system_parser.MULTIPLIER_TIME_FOR_END,
                'description': 'Multiplier expiration time'
            },
            'TIME_FOR_END_GAME': {
                'type': 'int',
                'default': 60,
                'in_your_game': self.system_parser.TIME_FOR_END_GAME,
                'description': 'End time of the game in time_mode'
            },
            'MAX_FACES_IN_MULTIPLAYER': {
                'type': 'int',
                'default': 3,
                'in_your_game': self.system_parser.MAX_FACES_IN_MULTIPLAYER,
                'description': 'The maximum number of persons that the game can track in multiplayer_mode'
            },
            'SEED': {
                'type': 'int',
                'default': 42,
                'in_your_game': self.system_parser.SEED,
                'description': 'Numpy engine probability number'
            },
            'IS_RECORD_VIDEO': {
                'type': 'bool',
                'default': False,
                'in_your_game': self.preloading_parser.IS_RECORD_VIDEO,
                'description': 'Whether to record gameplay video'
            },
            'IS_LOAD_DATA_FOR_GAME': {
                'type': 'bool',
                'default': False,
                'in_your_game': self.preloading_parser.IS_LOAD_DATA_FOR_GAME,
                'description': 'Is responsible for loading statistics of the last game from a json file'
            },
            'IS_LOAD_NUMPY_ENGINE': {
                'type': 'bool',
                'default': False,
                'in_your_game': self.preloading_parser.IS_LOAD_NUMPY_ENGINE,
                'description': 'Responsible for loading the state numpy engine'
            },
            'IS_LOAD_SEED': {
                'type': 'bool',
                'default': False,
                'in_your_game': self.preloading_parser.IS_LOAD_SEED,
                'description': 'Responsible for loading SEED for the numpy engine'
            },
            'IS_LOAD_CONSTANTS': {
                'type': 'bool',
                'default': False,
                'in_your_game': self.preloading_parser.IS_LOAD_CONSTANTS,
                'description': 'Responsible for loading constants from a file'
            }
        }
        
        return constants_data 