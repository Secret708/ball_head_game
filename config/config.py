from utils.utils import CreateGameLogger

from dataclasses import dataclass, field
from typing import List, Tuple, TypedDict, Dict

class PopColor(TypedDict):
    ball_color: str
    points_per_ball: int 
    timestamp: int | float
    ball_x: int
    ball_y: int
    combo: int
    
class DataGraphicPop(TypedDict):
    timestamp: int | float
    total_score: int | float
    level: int
    
class LevelStats(TypedDict):
    time: int | float
    balls_popped: int
    total_score: int | float
    
class PlayerFaces(TypedDict):
    x: int | float
    y: int | float
    width: int | float
    height: int | float
@dataclass
class PATHS:
    PATH_MODE: str='unknown'
    PATH_TO_OUTPUT_VIDEO: str='output_video_game.mp4'
    PATH_TO_AUDIO_BALLON_FILE: str='ballon_boom.mp3'
    PATH_TO_AUDIO_LEVEL_UP_FILE: str='level_up_sound.mp3'
    PATH_TO_AUDIO_BOOM_BOMB_FILE: str='ballon_bomb_boom.mp3'
    PATH_TO_FOLDER_FOR_STORING_JSON: str='game_logs'
    PATH_TO_FOLDER_FOR_STORING_APP_LOG: str='app_logs'
    PATH_TO_FOLDER_FOR_STORING_SOUNDS: str='sounds'
    PATH_TO_APP_LOG: str='app.log'
    PATH_TO_GAME_LOG: str='game.log'
    PATH_TO_FOLDER_FOR_STORING_GRAPHICS: str='graphics'
    PATHS_FOR_STORING_GAME_MODES_STATS: List[str]=field(default_factory=lambda:['multiplayer_mode', 'singleplayer_mode', 'time_mode'])
    PATH_TO_SAVE_GAME_STATS: str='stats_game.json'
    PATH_TO_SAVE_RECORD_STATS: str='record_stats.json'
    PATH_TO_SAVE_GAME_CONSTANTS: str='game_constants.json'
    PATH_TO_SAVE_POP_GRAPHIC: str='score_vs_time.png'
    PATH_TO_SAVE_LEVEL_GRAPHIC: str='level_vs_time.png'
    PATH_TO_SAVE_COLUMNAR_BALLS_GRAPHIC: str='columnar_balls_graphic.png'
    PATH_TO_SAVE_SPECIAL_COLUMNAR_BALLS_GRAPHIC: str='special_columnar_balls_graphic.png'
    PATH_TO_SAVE_COLUNMAR_COLOR_SCORES_GRAPHIC: str='points_by_color.png'
    PATH_TO_SAVE_POP_INTERVALS: str='pop_intervals.png'
    PATH_TO_SAVE_LEVEL_STATS: str='level_stats.json'
    PATH_TO_SAVE_HEATMAP: str='pop_heatmap.png'
    PATH_TO_SAVE_RECORD_TIME_MODE: str='time_mode_record.json'
    PATH_TO_SAVE_RECORD_MULTIPLAYER_MODE: str='multiplayer_mode_record.json'
    PATH_TO_SAVE_NUMPY_ENGINE: str='engine.pkl'
    PATH_TO_SAVE_NUMPY_SEED: str='seed.txt'
    PATH_TO_SAVE_COMBO_HISTORY: str='combo_history.png'
    
    def _get_all_paths(self) -> list:
        file_paths = [
            self.PATH_MODE,
            self.PATH_TO_OUTPUT_VIDEO,
            self.PATH_TO_AUDIO_BALLON_FILE,
            self.PATH_TO_AUDIO_LEVEL_UP_FILE,
            self.PATH_TO_AUDIO_BOOM_BOMB_FILE,
            self.PATH_TO_FOLDER_FOR_STORING_JSON,
            self.PATH_TO_FOLDER_FOR_STORING_APP_LOG,
            self.PATH_TO_FOLDER_FOR_STORING_SOUNDS,
            self.PATH_TO_APP_LOG,
            self.PATH_TO_GAME_LOG,
            self.PATH_TO_FOLDER_FOR_STORING_GRAPHICS,
            self.PATHS_FOR_STORING_GAME_MODES_STATS[0],
            self.PATHS_FOR_STORING_GAME_MODES_STATS[1],
            self.PATHS_FOR_STORING_GAME_MODES_STATS[2],
            self.PATH_TO_SAVE_GAME_STATS,
            self.PATH_TO_SAVE_RECORD_STATS,
            self.PATH_TO_SAVE_GAME_CONSTANTS,
            self.PATH_TO_SAVE_POP_GRAPHIC,
            self.PATH_TO_SAVE_LEVEL_GRAPHIC,
            self.PATH_TO_SAVE_COLUMNAR_BALLS_GRAPHIC,
            self.PATH_TO_SAVE_SPECIAL_COLUMNAR_BALLS_GRAPHIC,
            self.PATH_TO_SAVE_COLUNMAR_COLOR_SCORES_GRAPHIC,
            self.PATH_TO_SAVE_POP_INTERVALS,
            self.PATH_TO_SAVE_LEVEL_STATS,
            self.PATH_TO_SAVE_HEATMAP,
            self.PATH_TO_SAVE_RECORD_TIME_MODE,
            self.PATH_TO_SAVE_RECORD_MULTIPLAYER_MODE,
            self.PATH_TO_SAVE_NUMPY_ENGINE,
            self.PATH_TO_SAVE_NUMPY_SEED,
            self.PATH_TO_SAVE_COMBO_HISTORY
        ] 
        return file_paths
    
    def _get_file_extencion(self) -> list:
        extension_files = ['', '.mp4', '.mp3', '.mp3', '.mp3', '', '', '', '.log', '.log', '', '', '', '', '.json', '.json', '.json', '.png', '.png', '.png', '.png', '.png', '.png', '.json', '.png', '.json', '.json', '.pkl', '.txt', '.png']
        return extension_files
            
@dataclass
class CustomisationGame:
    LOGGER_NAME: str='GAME_LOG'
    MONITOR_NAME: str='BALL GAME'
    THICKNESS_LINE: int=2
    BALL_RADIUS: int=100
    MIN_BALL_RADIUS: int=30
    THICKNESS_TEXT: int=4
    TEXT_SIZE: float=1.2
    TOTAL_SCORE_POSITION: Tuple[int, int]=(10, 30)
    TIME_POSITION: Tuple[int, int]=(10, 70)
    SCORE_LEVEL_POSITION: Tuple[int, int]=(10, 110)
    BOOSTER_POSITION: Tuple[int, int]=(10, 150)
    COMBO_TEXT_POSITION: Tuple[int, int]=(10, 190)
    HITBOX_PERCENTAGES: float=0.2
    WEIGHTS: List[float]=field(default_factory=[0.5, 0.3, 0.5, 0.15, 0.05, 0.01, 0.15, 0.10, 0.10])
    COMBO_MAX_TIMESTAMP: float=1.0
    VOLUME: float=0.3
    COLORS_TO_SCORE: List[int]=field(default_factory=[1, 2, 1, 3, 5, 10, 'dead', '2X', '3X'])
    
@dataclass
class SystemGameCustomisation:
    GAME_MODE: str='singleplayer'
    MAX_TEST: int=5
    CAMERA_INDEX: int=0
    FRAME_WIDTH: int=1280
    FRAME_HEIGHT: int=720
    TRACKING_RANGE: int=1
    MIN_DETECTION_CONFIDENCE: float=0.6
    BALL_SPAWN_COOLDOWN: int=1
    BALL_RADIUS_INCREMENT: int=5
    GENERATION_ATTEMPS: int=100
    POINTS_PER_LEVEL: int=30
    LEVEL_UP_INCREMENT: int=10
    WEIGHTS_INCREMENT: float=0.1
    MULTIPLIER_TIME_FOR_END: int=10
    TIME_FOR_END_GAME: int=60
    MAX_FACES_IN_MULTIPLAYER: int=3
    SEED: int=42
    
@dataclass
class Preloading:
    IS_RECORD_VIDEO: bool=False
    IS_LOAD_DATA_FOR_GAME: bool=False
    IS_LOAD_NUMPY_ENGINE: bool=False
    IS_LOAD_SEED: bool=False
    IS_LOAD_CONSTANTS: bool=False
    
@dataclass(frozen=True)  
class ApplicationParams:
    VERSION: str='1.0'
    WIDTH: int=400
    HEIGHT: int=500
    APPLOGGERNAME: str='APP_LOG'
    
@dataclass
class GameParams:
    IS_MULTIPLAYER: bool=False
    total_score: int=0
    score: int=0
    level: int=0
    combo: int=1
    point_multiplier: int=0
    game_time: (int | float)=0
    start_time: (int | float)=0
    new_cooldown: (int | float)=0
    IS_BALL_IN_FRAME: bool=False
    ball_position: (tuple[int | float, int | float] | None)=None
    spawn_time: (int | float)=0
    writer: any=None
    cap: any=None
    fps: (float | int)=0
    pygame_is_not_init: bool=False
    level_stats: (List[Dict[LevelStats]] | None)=None
    popped_colors: (list[PopColor] | None)=None
    data_graphic_pop: (list[DataGraphicPop] | None)=None
    combo_counter_item: int=0
    multiplayer_faces: (None | list[PlayerFaces])=None
    balls_popped: (int | None)=None
    bbox: (None | tuple[int | float, int | float, int | float, int | float])=None
    DEAD: bool=False
    point_multiplier_time: (int | float)=0