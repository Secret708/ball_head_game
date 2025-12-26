from config.config import PATHS, GameParams, SystemGameCustomization, LevelStats
from utils.utils import CreateGameLogger

from typing import List, Dict
from pathlib import Path
import json
import time

class JsonLoader():
    """
        Initializes the paths, constants, and variables required for the class
    """
    def __init__(self):
        self.paths_parser = PATHS()
        self.params = GameParams()
        self.system_parser = SystemGameCustomization()
        self.logger = CreateGameLogger()
        
        self.total_score = self.params.total_score
        self.score = self.params.score
        self.level = self.params.level
        self.game_time = self.params.game_time
        self.combo = self.params.combo
        self.POINTS_PER_LEVEL = self.system_parser.POINTS_PER_LEVEL
        self.ball_position = self.params.ball_position
        self.BALL_SPAWN_COOLDOWN = self.system_parser.BALL_SPAWN_COOLDOWN
        self.IS_BALL_IN_FRAME = self.params.IS_BALL_IN_FRAME
        
        self.GAME_DATA_DIR = Path(self.paths_parser.PATH_TO_FOLDER_FOR_STORING_JSON)
        self.PATH_MODE = self.paths_parser.PATH_MODE
        self.PATH_TO_SAVE_GAME_STATS = self.paths_parser.PATH_TO_SAVE_GAME_STATS
        self.GAME_MODE = self.system_parser.GAME_MODE
        
        self.path_to_json_stats = self.GAME_DATA_DIR / self.PATH_MODE / self.PATH_TO_SAVE_GAME_STATS

    def _change_data(self) -> None:
        """An auxiliary function for updating data in game variables

        Returns:
            None: Get updated variables with data from a json file
        """
        try:
            self.params.total_score = self.total_score
            self.params.score = self.score
            self.params.level = self.level
            self.params.game_time = self.game_time
            self.params.combo = self.combo
            self.system_parser.POINTS_PER_LEVEL = self.POINTS_PER_LEVEL
            self.params.ball_position = self.ball_position
            self.system_parser.BALL_SPAWN_COOLDOWN = self.BALL_SPAWN_COOLDOWN
            self.params.IS_BALL_IN_FRAME = self.IS_BALL_IN_FRAME
            
            return None
        
        except Exception as e:
            self.logger.record_log(message=f'Unable to change game data due to an unknown error: {e}', log_type='error')
            return None    
    
    def load_json_data(self) -> None:
        """Loading statistics from a file into game variables

        Returns:
            None: Getting game variables with data from a json file
        """
        try:
            self.logger.record_log(message='I am starting to download statistics from the last game', log_type='info')
            if self.path_to_json_stats.exists():
                game_data = json.loads(self.path_to_json_stats.read_text(encoding='utf-8'))
                self.total_score = game_data.get('total_score', 0)
                self.game_time = game_data.get('time', 0)
                self.level = game_data.get('level', 0)
                self.score = game_data.get('score', 0)
                self.POINTS_PER_LEVEL = game_data.get('POINTS_PER_LEVEL', 0)
            
                self.logger.record_log(message=f'Your GAME_MODE has been changed from {self.GAME_MODE} to {game_data["game_mode"]}', log_type='info')
                self.GAME_MODE = game_data.get('game_mode', 0)
            
                self.start_time = time.time() - self.game_time
                if self.level > 2:
                    self.new_cooldown = float(self.BALL_SPAWN_COOLDOWN) - (self.level / 10) + 0.2
                    self.new_cooldown = max(0.2, self.new_cooldown)
                else:
                    self.new_cooldown = self.BALL_SPAWN_COOLDOWN
                
                self.IS_BALL_IN_FRAME = False
                self.ball_position = None
                self.spawn_time = time.time()
            
                self.logger.record_log(message=f"Game restored: level={self.level}, score={self.score}, total={self.total_score}", log_type='info')
                self.logger.record_log(message=f'New cooldown has become: {self.new_cooldown}', log_type='info')
                self.logger.record_log(message=f'New POINTS_PER_LEVEL has become: {self.POINTS_PER_LEVEL}', log_type='info')
                self.logger.record_log(message='Statistics are loaded into variables', log_type='info')
                self._change_data()
            
                return None
            else:
                self.logger.record_log(message='', log_type='info')
                return None
            
        except (OSError, json.JSONDecodeError, ValueError, KeyError) as e:
            self.logger.record_log(message=f"Failed to parse JSON: {e}", log_type='error')
            return None
        
class JsonCreator():
    """
        Initializes the paths, constants, and variables required for the class
    """
    def __init__(self):
        self.system_parser = SystemGameCustomization()
        self.logger = CreateGameLogger()
        self.paths_parser = PATHS()
        self.params = GameParams()
        
        self.total_score = self.params.total_score
        self.game_time = round(self.params.game_time)
        self.level = self.params.level
        self.score = self.params.score
        self.POINTS_PER_LEVEL = self.system_parser.POINTS_PER_LEVEL
        self.GAME_MODE = self.system_parser.GAME_MODE
        
        self.GAME_DATA_DIR = Path(self.paths_parser.PATH_TO_FOLDER_FOR_STORING_JSON)
        self.PATH_MODE = self.paths_parser.PATH_MODE
        self.PATH_TO_SAVE_GAME_STATS = self.paths_parser.PATH_TO_SAVE_GAME_STATS
        self.PATH_TO_SAVE_LEVEL_STATS = self.paths_parser.PATH_TO_SAVE_LEVEL_STATS
        
        self.path_to_json_stats = self.GAME_DATA_DIR / self.PATH_MODE / self.PATH_TO_SAVE_GAME_STATS
        self.path_to_level_stats = self.GAME_DATA_DIR / self.PATH_MODE / self.PATH_TO_SAVE_LEVEL_STATS
        
    def create_stats(self, level_stats: Dict[str, List[LevelStats]]) -> None:
        """Records level statistics and overall game statistics in a json file

        Args:
            level_stats (Dict[List[LevelStats]]): A list dictionary that contains game statistics by level
            Here's what's stored in it:
                - time (int | float): the time of the player's transition to a new level
                - balls_popped (int): the number of popped balls at the time of the level update
                - total_score (int | float): the number of points earned per level

        Returns:
            None: Saves or updates file statistics
        """
        try:
            game_data = {
                'total_score': self.total_score,
                'time': self.game_time,
                'level': self.level,
                'score': self.score,
                'POINTS_PER_LEVEL': self.POINTS_PER_LEVEL,
                'game_mode': self.GAME_MODE
            }
            self.path_to_json_stats.write_text(json.dumps(game_data, ensure_ascii=False, indent=4), encoding='utf-8')
            self.logger.record_log(message='The game statistics are recorded in a file', log_type='info')
            
            self.path_to_level_stats.write_text(json.dumps(level_stats, ensure_ascii=False, indent=4), encoding='utf-8')
            self.logger.record_log(message=f'The level statistics were written to a file: {self.path_to_level_stats}', log_type='info')
            return None
            
        except (OSError, json.JSONDecodeError, ValueError, KeyError) as e:
            self.logger.record_log(message=f"Failed to load JSON: {e}", log_type='error')
            return None
        
    def create_json_with_game_constants(self) -> None:
        """Save the values of all constants used in the game
        
        Returns:
            None: Records and saves all the constants used in the game to a file
        """
        pass
    
class JsonUpdater():
    """
        Initializes the paths, constants, and variables required for the class
    """
    def __init__(self):
        self.system_parser = SystemGameCustomization()
        self.paths_parser = PATHS()
        self.logger = CreateGameLogger()
        self.params = GameParams()
        
        self.total_score = self.params.total_score
        self.game_time = round(self.params.game_time)
        self.level = self.params.level
        self.score = self.params.score
        self.POINTS_PER_LEVEL = self.system_parser.POINTS_PER_LEVEL
        self.GAME_MODE = self.system_parser.GAME_MODE
        
        self.GAME_DATA_DIR = Path(self.paths_parser.PATH_TO_FOLDER_FOR_STORING_JSON)
        self.PATH_MODE = self.paths_parser.PATH_MODE
        self.PATH_TO_SAVE_RECORD_STATS = self.paths_parser.PATH_TO_SAVE_RECORD_STATS
        self.PATH_TO_SAVE_RECORD_TIME_MODE = self.paths_parser.PATH_TO_SAVE_RECORD_TIME_MODE
        self.PATH_TO_SAVE_RECORD_MULTIPLAYER_MODE = self.paths_parser.PATH_TO_SAVE_RECORD_MULTIPLAYER_MODE

        self.path_to_record_in_singleplayer_mode = self.GAME_DATA_DIR / self.PATH_MODE / self.PATH_TO_SAVE_RECORD_STATS
        self.path_to_record_in_multiplayer_mode = self.GAME_DATA_DIR / self.PATH_MODE / self.PATH_TO_SAVE_RECORD_MULTIPLAYER_MODE
        self.path_to_record_in_time_mode = self.GAME_DATA_DIR / self.PATH_MODE / self.PATH_TO_SAVE_RECORD_TIME_MODE
        
    def _write_record(self, path_to_file: Path, mode: str) -> None:
        """An auxiliary function for saving a record in different game modes

        Args:
            path_to_file (Path): The path to the file to save the record
            mode (str): What game mode is the game currently using

        Returns:
            None: Creates or updates a record file
        """
        if path_to_file.exists():
            record_game_data = json.loads(Path(path_to_file).read_text(encoding='utf-8'))
            record_total_score = record_game_data.get('total_score', 0)
            if record_total_score < self.total_score:
                new_record_data = {
                    'total_score': self.total_score,
                    'time': self.game_time,
                    'level': self.level,
                    'score': self.score,
                    'POINTS_PER_LEVEL': self.POINTS_PER_LEVEL,
                    'game_mode': self.GAME_MODE
                }
                path_to_file.write_text(json.dumps(new_record_data, ensure_ascii=False, indent=4), encoding='utf-8')
                self.logger.record_log(message=f'The record file in {mode} mode has been created', log_type='info')
            else:
                self.logger.record_log(message=f'No new record in {mode} mode has been set. Record_total_score: {record_total_score} > Total_score: {self.total_score}', log_type='info')
        else:
            first_record_data = {
                'total_score': self.total_score,
                'time': self.game_time,
                'level': self.level,
                'score': self.score,
                'POINTS_PER_LEVEL': self.POINTS_PER_LEVEL,
                'game_mode': self.GAME_MODE
            }
            path_to_file.write_text(json.dumps(first_record_data, ensure_ascii=False, indent=4), encoding='utf-8')
            self.logger.record_log(message=f'The record file in {mode} mode has been created', log_type='info')        
            
        return None
           
    def is_new_record(self) -> None:
        """A function that calls a helper function to create or update json statistics

        Returns:
            None: A record file is created or updated
        """
        if self.PATH_MODE == 'singleplayer_mode':
            self._write_record(path_to_file=self.path_to_record_in_singleplayer_mode, mode='singleplayer')
        elif self.PATH_MODE == 'multiplayer_mode':
            self._write_record(path_to_file=self.path_to_record_in_multiplayer_mode, mode='multiplayer')
        elif self.PATH_MODE == 'time_mode':
            self._write_record(path_to_file=self.path_to_record_in_time_mode, mode='time')
        
        return None

# в конце всего сделать функцию, сохраняющую константы в файл