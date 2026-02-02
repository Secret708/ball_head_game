from dataclasses import dataclass, field
from typing import List, Tuple, TypedDict, Dict, Any

class PopColor(TypedDict):
    """This class shows what data a particular dictionary stores in itself

    Attributes:
        ball_color (str): color of the ball
        points_per_ball (int): number of points per ball
        timestamp (int | float): the time when the balloon burst
        ball_x (int): ball position in x
        ball_y (int): ball position in y
        combo (int): combo series that was at that time
    """
    ball_color: str
    points_per_ball: int 
    timestamp: int | float
    ball_x: int
    ball_y: int
    combo: int
    
class DataGraphicPop(TypedDict):
    """This class shows what data is included in the DataGraphicPop

    Attributes:
        timestamp (int | float): the time when the balloon burst
        total_score (int | float): the total number of points at a given point in the game
        level (int): current difficulty level
    """
    timestamp: int | float
    total_score: int | float
    level: int
    
class LevelStats(TypedDict):
    """This class shows what data is included in LevelStats

    Attributes:
        time (int | float): time at the moment of level update
        balls_popped (int): number of popped balloons
        total_score (int | float): total points at the moment
    """
    time: int | float
    balls_popped: int
    total_score: int | float
    
class PlayerFaces(TypedDict):
    """This class demonstrates what data is included in PlayerFaces

    Attributes:
        x (int | float): x coordinate of face rectangle
        y (int | float): y coordinate of face rectangle
        width (int | float): width of the rectangle
        height (int | float): height of the rectangle
    """
    x: int | float
    y: int | float
    width: int | float
    height: int | float

@dataclass
class PATHS:
    """Dataclass for storing paths

    Attributes:
        PATH_MODE (str): a specific mode for the main game setting
        PATH_TO_OUTPUT_VIDEO (str): path to the output video
        PATH_TO_AUDIO_BALLON_FILE (str): path to balloon popping audio
        PATH_TO_AUDIO_LEVEL_UP_FILE (str): path to audio with level boost
        PATH_TO_AUDIO_BOOM_BOMB_FILE (str): path to the audio explosion
        PATH_TO_FOLDER_FOR_STORING_JSON (str): path to the folder for storing json
        PATH_TO_FOLDER_FOR_STORING_APP_LOG (str): path to the folder for storing application logs
        PATH_TO_FOLDER_FOR_STORING_SOUNDS (str): path to the folder for storing sounds
        PATH_TO_APP_LOG (str): path to the file with the application log
        PATH_TO_GAME_LOG (str): path to the game log file
        PATH_TO_FOLDER_FOR_STORING_GRAPHICS (str): path to the folder for storing graphs
        PATHS_FOR_STORING_GAME_MODES_STATS (list[str]): a list of paths for storing files created by the game, divided into modes (singleplayer, multiplayer, and time_mode)
        PATH_TO_SAVE_GAME_STATS (str): the way to save game statistics
        PATH_TO_SAVE_RECORD_STATS (str): the path to maintaining records
        PATH_TO_SAVE_GAME_CONSTANTS (str): the path to preserving game constants
        PATH_TO_SAVE_POP_GRAPHIC (str): the way to preserve the pop chart
        PATH_TO_SAVE_LEVEL_GRAPHIC (str): path to saving the graph by levels
        PATH_TO_SAVE_COLUMNAR_BALLS_GRAPHIC (str): path to save a bar chart by balls
        PATH_TO_SAVE_SPECIAL_COLUMNAR_BALLS_GRAPHIC (str): the path to saving a bar chart by special balls
        PATH_TO_SAVE_COLUMNAR_COLOR_SCORES_GRAPHIC (str): way to save a bar chart of the number of points for balls
        PATH_TO_SAVE_POP_INTERVALS (str): way to save the graph of intervals between balloon bursts
        PATH_TO_SAVE_LEVEL_STATS (str): the way to save level statistics
        PATH_TO_SAVE_HEATMAP (str): path to save heatmap graph
        PATH_TO_SAVE_RECORD_TIME_MODE (str): path to saving a record in time mode
        PATH_TO_SAVE_RECORD_MULTIPLAYER_MODE (str): How to save a high score in multiplayer mode
        PATH_TO_SAVE_NUMPY_ENGINE (str): path to saving the state of the numpy engine
        PATH_TO_SAVE_NUMPY_SEED (str): the path to saving SEED
        PATH_TO_SAVE_COMBO_HISTORY (str): the way to save the combo history graph
    """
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
    PATH_TO_SAVE_COLUMNAR_COLOR_SCORES_GRAPHIC: str='points_by_color.png'
    PATH_TO_SAVE_POP_INTERVALS: str='pop_intervals.png'
    PATH_TO_SAVE_LEVEL_STATS: str='level_stats.json'
    PATH_TO_SAVE_HEATMAP: str='pop_heatmap.png'
    PATH_TO_SAVE_RECORD_TIME_MODE: str='time_mode_record.json'
    PATH_TO_SAVE_RECORD_MULTIPLAYER_MODE: str='multiplayer_mode_record.json'
    PATH_TO_SAVE_NUMPY_ENGINE: str='engine.pkl'
    PATH_TO_SAVE_NUMPY_SEED: str='seed.txt'
    PATH_TO_SAVE_COMBO_HISTORY: str='combo_history.png'
    
    def _get_all_paths(self) -> list:
        """Helper function that gets the full list of paths

        Returns:
            list: list with paths to all files
        """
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
            self.PATH_TO_SAVE_GAME_STATS,
            self.PATH_TO_SAVE_RECORD_STATS,
            self.PATH_TO_SAVE_GAME_CONSTANTS,
            self.PATH_TO_SAVE_POP_GRAPHIC,
            self.PATH_TO_SAVE_LEVEL_GRAPHIC,
            self.PATH_TO_SAVE_COLUMNAR_BALLS_GRAPHIC,
            self.PATH_TO_SAVE_SPECIAL_COLUMNAR_BALLS_GRAPHIC,
            self.PATH_TO_SAVE_COLUMNAR_COLOR_SCORES_GRAPHIC,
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
    
    def _get_file_extension(self) -> list:
        """Helper function that gets the full list of extensions of all source files

        Returns:
            list: list of file extensions
        """
        extension_files = ['', '.mp4', '.mp3', '.mp3', '.mp3', '', '', '', '.log', '.log', '', '.json', '.json', '.json', '.png', '.png', '.png', '.png', '.png', '.png', '.json', '.png', '.json', '.json', '.pkl', '.txt', '.png']
        return extension_files
            
@dataclass
class CustomizationGame:
    """Dataclass with game customization parameters
    
    Attributes:
        LOGGER_NAME (str): logger name
        MONITOR_NAME (str): monitor name
        THICKNESS_LINE (int): line thickness used in cv2
        BALL_RADIUS (int): radius of a sphere
        MIN_BALL_RADIUS (int): minimum radius of a sphere
        THICKNESS_TEXT (int): text thickness used in cv2
        TEXT_SIZE (float): text size
        TOTAL_SCORE_POSITION (Tuple[int, int]): position of the total score field on the screen
        TIME_POSITION (Tuple[int, int]): position of the time field on the screen
        SCORE_LEVEL_POSITION (Tuple[int, int]): position of the level field on the screen
        BOOSTER_POSITION (Tuple[int, int]): position of the boost field on the screen
        COMBO_TEXT_POSITION (Tuple[int, int]): position of the combo field on the screen
        HITBOX_PERCENTAGES (float): hitbox reduction percentage
        WEIGHTS (List[float]): weights for numpy engine
        COMBO_MAX_TIMESTAMP (float): maximum combo streak increase time
        VOLUME (float): sound volume
        COLORS_TO_SCORE (List[int | str]): a list showing what colors of balls are worth how mAny points
    """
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
    WEIGHTS: List[float]=field(default_factory=lambda: [0.21645, 0.12987, 0.21645, 0.06494, 0.21645, 0.00433, 0.06494, 0.04329, 0.04329])
    COMBO_MAX_TIMESTAMP: float=1.0
    VOLUME: float=0.3
    COLORS_TO_SCORE: List[int | str]=field(default_factory=lambda: [1, 2, 1, 3, 5, 10, 'dead', '2X', '3X'])
    
@dataclass
class SystemGameCustomization:
    """Dataclass with game system parameters
    
    Attributes:
        GAME_MODE (str): game mode, which defines PATH_MODE and the main game setting
        MAX_TEST (int): maximum number of camera checks to find indices
        CAMERA_INDEX (int): camera index used cv2
        FRAME_WIDTH (int): camera frame width
        FRAME_HEIGHT (int): camera frame height
        TRACKING_RANGE (int): tracking range for face
        MIN_DETECTION_CONFIDENCE (float): minimum threshold of neural network confidence for drawing a face
        BALL_SPAWN_COOLDOWN (int): new ball spawn cooldown time
        BALL_RADIUS_INCREMENT (int): minimal reduction in ball radius
        GENERATION_ATTEMPS (int): attempts to generate a new ball
        POINTS_PER_LEVEL (int): number of points to move to a new level
        LEVEL_UP_INCREMENT (int): number of points by which POINTS_PER_LEVEL will be increased
        WEIGHTS_INCREMENT (float): increase to adjust the probability of balls appearing on each level
        MULTIPLIER_TIME_FOR_END (int): multiplier expiration time
        TIME_FOR_END_GAME (int): end time of the game in time mode
        MAX_FACES_IN_MULTIPLAYER (int): the maximum number of persons that the game can track in multiplayer mode
        SEED (int): numpy engine probability number
    """
    GAME_MODE: str='time_mode'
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
    WEIGHTS_INCREMENT: float=0.001
    MULTIPLIER_TIME_FOR_END: int=5
    TIME_FOR_END_GAME: int=60
    MAX_FACES_IN_MULTIPLAYER: int=3
    SEED: int=123
    
@dataclass
class Preloading:
    """Dataclass with contacts responsible for downloading and recording videos
    
    Attributes:
        IS_RECORD_VIDEO (bool): responsible for video recording
        IS_LOAD_DATA_FOR_GAME (bool): is responsible for loading statistics of the last game from a json file
        IS_LOAD_NUMPY_ENGINE (bool): responsible for loading the state numpy engine
        IS_LOAD_SEED (bool): responsible for loading SEED for the numpy engine
        IS_LOAD_CONSTANTS (bool): responsible for loading constants from a file 
    """
    IS_RECORD_VIDEO: bool=False
    IS_LOAD_DATA_FOR_GAME: bool=False
    IS_LOAD_NUMPY_ENGINE: bool=False
    IS_LOAD_SEED: bool=False
    IS_LOAD_CONSTANTS: bool=False
    
@dataclass(frozen=True)  
class ApplicationParams:
    """Dataclass with application parameters
    
    Attributes:
        VERSION (str): application version
        WIDTH (int): application window width
        HEIGHT (int): application window height
        APPLOGGERNAME (str): logger name for the application
    """
    VERSION: str='1.0'
    WIDTH: int=400
    HEIGHT: int=500
    APPLOGGERNAME: str='APP_LOG'
    
@dataclass
class GameParams:
    """Dataclass, temporary parameters and flags for the game are stored
    
    Attributes:
        IS_MULTIPLAYER (bool): a flag that determines whether the user is playing in multiplayer mode
        IS_TIME_FOR_END_GAME_MODE (bool): A flag indicating that the user is playing in time_mode
        multipliers_is_run (bool): a flag indicating whether multiplayer is currently active
        total_score (int): total points
        score (int): points to move to a new layer level
        level (int): difficulty level
        combo (int): combo series
        point_multiplier (int): multiplier value
        game_time (int | float): game time
        start_time (int | float): start time
        new_cooldown (int | float): new cooldown for ball spawning
        IS_BALL_IN_FRAME (bool): a flag indicating whether there is a ball in the frame
        ball_position (tuple[int | float, int | float] | None): ball position in x and y
        spawn_time (int | float): last ball spawn time
        writer (Any): video note taker
        cap (Any): camera
        fps (float | int): fps in game and camera
        pygame_is_not_init (bool): pygame initialization flag
        level_stats (Dict[str, LevelStats]): list with statistics by level
        popped_colors (list[PopColor]): list with statistics of popped balloons
        data_graphic_pop (list[DataGraphicPop]): list with statistics of burst balloons for graphs
        combo_counter_item (int): index of the last recorded popped ball in the list
        multiplayer_faces (list[PlayerFaces]): list with rectangle coordinates of players' faces
        balls_popped (int | None): number of popped balloons
        bbox (None | tuple[int | float, int | float, int | float, int | float]): rectangle coordinates of a specific person
        DEAD (bool): a flag indicating whether the user died from the bomb ball
        point_multiplier_time (int | float): multiplier startup time
        COLOR_TO_NAME_COLOR (dict[tuple[int, int, int], str]): a dictionary of the colors of balloons based on their RGB color
        BALL_COLORS (list[tuple[int, int, int]]): list of all ball colors
        ball_color (tuple | None): color of one ball
        drawing_canvas (Any | None): drawing canvas for creating output frame in cv2
        COLOR_TO_SCORE_2 (dict[tuple[int, int, int], int | str]): a dictionary showing how a color is named by its RGB
        engine (Any | None): Numpy Engine
    """
    IS_MULTIPLAYER: bool=False
    IS_TIME_FOR_END_GAME_MODE: bool=False
    multipliers_is_run: bool=False
    total_score: int=0
    score: int=0
    level: int=1
    combo: int=1
    point_multiplier: int=1
    game_time: (int | float)=0
    start_time: (int | float)=0
    new_cooldown: (int | float)=0
    IS_BALL_IN_FRAME: bool=False
    ball_position: (tuple[int | float, int | float] | None)=None
    spawn_time: (int | float)=0
    writer: Any=None
    cap: Any=None
    fps: (float | int)=0
    pygame_is_not_init: bool=True
    level_stats: Dict[str, LevelStats]=field(default_factory=lambda: {})
    popped_colors: list[PopColor]=field(default_factory=lambda: [])
    data_graphic_pop: list[DataGraphicPop]=field(default_factory=lambda: [])
    combo_counter_item: int=0
    multiplayer_faces: list[PlayerFaces]=field(default_factory=lambda: [])
    balls_popped: int=0 
    bbox: (None | tuple[int | float, int | float, int | float, int | float])=None
    DEAD: bool=False
    point_multiplier_time: (int | float)=0
    COLOR_TO_NAME_COLOR: dict[tuple[int, int, int], str]=field(default_factory=lambda: {(255, 0, 0): 'blue', (0, 255, 0): 'green', (0, 0, 255): 'red', (0, 255, 255): 'yellow', (255, 255, 255): 'white', (255, 0, 255): 'purple', (0, 0, 0): 'black', (203, 192, 255): 'pink', (255, 255, 0): 'cyan'})
    BALL_COLORS: list[tuple[int, int, int]]=field(default_factory=lambda: [(255, 0, 0), (0, 255, 0), (0, 0, 255), (0, 255, 255), (255, 255, 255), (255, 0, 255), (0, 0, 0), (203, 192, 255), (255, 255, 0)])
    ball_color: (tuple | None)=None
    drawing_canvas: (Any | None)=None
    COLOR_TO_SCORE_2: dict[tuple[int, int, int], int | str] = field(init=False)
    engine: (Any | None)=None
    
    def __post_init__(self):
        cust_game = CustomizationGame()
        self.COLOR_TO_SCORE_2 = {
            (255, 0, 0): cust_game.COLORS_TO_SCORE[0], 
            (0, 255, 0): cust_game.COLORS_TO_SCORE[1], 
            (0, 0, 255): cust_game.COLORS_TO_SCORE[2], 
            (0, 255, 255): cust_game.COLORS_TO_SCORE[3], 
            (255, 255, 255): cust_game.COLORS_TO_SCORE[4], 
            (255, 0, 255): cust_game.COLORS_TO_SCORE[5], 
            (0, 0, 0): cust_game.COLORS_TO_SCORE[6], 
            (203, 192, 255): cust_game.COLORS_TO_SCORE[7], 
            (255, 255, 0): cust_game.COLORS_TO_SCORE[8]
        }
        
@dataclass    
class GameConfig:
    paths: PATHS = field(default_factory=PATHS)
    customization: CustomizationGame = field(default_factory=CustomizationGame)
    system: SystemGameCustomization = field(default_factory=SystemGameCustomization)
    preloading: Preloading = field(default_factory=Preloading)
    game_params: GameParams = field(default_factory=GameParams)
    
config = GameConfig()
