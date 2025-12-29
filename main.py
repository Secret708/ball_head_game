import cv2
import mediapipe as mp
from screeninfo import get_monitors
import numpy as np
import pygame
import time
from pathlib import Path
import json
import logging
import matplotlib.pyplot as plt
import pickle as pkl

logging.getLogger('matplotlib').setLevel(logging.WARNING)

class BallHeadGame():
    def __init__(self,
        PATH_TO_OUTPUT_VIDEO: str='output_video_game.mp4',
        PATH_TO_AUDIO_BALLON_FILE: str='ballon_boom.mp3',
        PATH_TO_AUDIO_LEVEL_UP_FILE: str='level_up_sound.mp3',
        PATH_TO_AUDIO_BOOM_BOMB_FILE: str='ballon_bomb_boom.mp3',
        PATH_TO_FOLDER_FOR_STORING_JSON: str='game_logs',
        PATH_TO_FOLDER_FOR_STORING_GRAPHICS: str='graphics',
        PATH_TO_FOLDER_FOR_STORING_SOUNDS: str='sounds',
        PATHS_FOR_STORING_GAME_MODES_STATS: list[str, str, str]=['multiplayer_mode', 'singleplayer_mode', 'time_mode'],
        PATH_TO_SAVE_GAME_STATS: str='stats_game.json',
        PATH_TO_SAVE_RECORD_STATS: str='record_stats.json',
        PATH_TO_SAVE_GAME_CONSTANTS: str='game_constants.json',
        PATH_TO_SAVE_POP_GRAPHIC: str='score_vs_time.png',
        PATH_TO_SAVE_LEVEL_GRAPHIC: str='level_vs_time.png',
        PATH_TO_SAVE_COLUMNAR_BALLS_GRAPHIC: str='columnar_balls_graphic.png',
        PATH_TO_SAVE_COLUNMAR_COLOR_SCORES_GRAPHIC: str='points_by_color.png',
        PATH_TO_SAVE_POP_INTERVALS: str='pop_intervals.png',
        PATH_TO_SAVE_LEVEL_STATS: str='level_stats.json',
        PATH_TO_SAVE_HEATMAP: str='pop_heatmap.png',
        PATH_TO_SAVE_RECORD_TIME_MODE: str='time_mode_record.json',
        PATH_TO_SAVE_RECORD_MULTIPLAYER_MODE: str='multiplayer_mode_record.json',
        PATH_TO_SAVE_ENGINE: str='engine_state.pkl',
        PATH_TO_SAVE_NUMPY_SEED: str='seed.txt',
        GAME_MODE: str='singleplayer',
        LOGGER_NAME: str='GAME_LOG',
        CAMERA_INDEX: int=0,
        FRAME_WIDTH: int=1280,
        FRAME_HEIGHT: int=720,
        TRACKING_RANGE: int=1,
        MIN_DETECTION_CONFIDENCE: float=0.6,
        THICKNESS_LINE: int=2,
        BALL_SPAWN_COOLDOWN: int=1,
        BALL_RADIUS: int=100,
        MIN_BALL_RADIUS: int=30,
        BALL_RADIUS_INCREMENT: int=5,
        GENERATION_ATTEMPS: int=100,
        THICKNESS_TEXT: int=4,
        TEXT_SIZE: float=1.2,
        TOTAL_SCORE_POSITION: tuple[int, int]=(10, 30),
        TIME_POSITION: tuple[int, int]=(10, 70),
        SCORE_LEVEL_POSITION: tuple[int, int]=(10, 110),
        BOOSTER_POSITION: tuple[int, int]=(10, 150),
        COMBO_TEXT_POSITION: tuple[int, int]=(10, 190),
        POINTS_PER_LEVEL: int=30,
        LEVEL_UP_INCREMENT: int=10,
        IS_LOAD_DATA_FOR_GAME: bool=False,
        HITBOX_PERCENTAGES: float=0.2,
        WEIGHTS: list[float, float, float, float, float, float, float, float, float]=[0.21645, 0.12987, 0.21645, 0.06494, 0.21645, 0.00433, 0.06494, 0.04329, 0.04329],
        WEIGHTS_INCREMENT: float=0.01,
        COLORS_TO_SCORE: list[int, int, int, int, int, int, str, str, str]=[1, 2, 1, 3, 5, 10, 'dead', '2X', '3X'],
        COMBO_MAX_TIMESTAMP: float=1.0,
        MAX_FACES_IN_MULTIPLAYER: int=3,
        IS_RECORD_VIDEO: bool=False,
        VOLUME: float=0.3,
        TIME_FOR_END_GAME: int=60,
        MULTIPLIER_TIME_FOR_END: int=10,
        IS_LOAD_NUMPY_SEED: bool=False,
        IS_LOAD_NUMPY_ENGINE: bool=False,
        SEED: int=123
        ):
        self.PATH_TO_SAVE_NUMPY_SEED = PATH_TO_SAVE_NUMPY_SEED
        self.PATH_TO_SAVE_ENGINE = PATH_TO_SAVE_ENGINE
        self.IS_LOAD_NUMPY_SEED = IS_LOAD_NUMPY_SEED
        self.IS_LOAD_NUMPY_ENGINE = IS_LOAD_NUMPY_ENGINE
        self.PATH_TO_FOLDER_FOR_STORING_JSON = PATH_TO_FOLDER_FOR_STORING_JSON
        self.PATH_TO_FOLDER_FOR_STORING_SOUNDS = Path(PATH_TO_FOLDER_FOR_STORING_SOUNDS)
        self.PATH_TO_AUDIO_BOOM_BOMB_FILE = PATH_TO_AUDIO_BOOM_BOMB_FILE
        self.PATH_TO_FOLDER_FOR_STORING_GRAPHICS = PATH_TO_FOLDER_FOR_STORING_GRAPHICS
        self.PATHS_FOR_STORING_GAME_MODES_STATS = PATHS_FOR_STORING_GAME_MODES_STATS
        self.GAME_DATA_DIR = Path(self.PATH_TO_FOLDER_FOR_STORING_JSON)
        self.GAME_DATA_DIR.mkdir(exist_ok=True)
        self.GAME_GRAPHICS_DIR = Path(self.PATH_TO_FOLDER_FOR_STORING_GRAPHICS)
        self.GAME_GRAPHICS_DIR.mkdir(exist_ok=True)
        self.PATH_MODE = 'unknown'
        for i in range(3):
            Path(self.GAME_GRAPHICS_DIR / self.PATHS_FOR_STORING_GAME_MODES_STATS[i]).mkdir(exist_ok=True)
            Path(self.GAME_DATA_DIR / self.PATHS_FOR_STORING_GAME_MODES_STATS[i]).mkdir(exist_ok=True)
        self.LOGGER_NAME = LOGGER_NAME
        self.is_path_mode(mode=GAME_MODE)
        self.logger = self.get_logger()
        self.logger.info('We start the game and initialize the necessary constants')
        self.CAMERA_INDEX = CAMERA_INDEX
        self.IS_MULTIPLAYER = False
        self.IS_TIME_FOR_END_GAME_MODE = False
        self.IS_RECORD_VIDEO = IS_RECORD_VIDEO
        SRC_WIDTH, SRC_HEIGHT = self.get_monitor_size()
        self.SEED = None  
        if self.IS_LOAD_NUMPY_SEED:
            self.load_seed()
        else:          
            if SEED > 1000000:
                self.logger.error('Error. The limits have been exceeded.')
                raise ValueError('SEED must be less than 1000000')
            else:
                if SEED == 42:
                    self.SEED = None
                    self.logger.info(f'SEED: {self.SEED}')
                else:
                    self.SEED = SEED
                    self.logger.info(f'SEED: {self.SEED}')
        if FRAME_WIDTH > SRC_WIDTH or FRAME_HEIGHT > SRC_HEIGHT:
            self.logger.error('Error. The limits have been exceeded.')
            raise ValueError('FRAME_WIDTH or FRAME_HEIGHT cant be that big')
        if GAME_MODE != 'singleplayer' and GAME_MODE != 'multiplayer' and GAME_MODE != 'time_mode':
            self.logger.error('Error. The limits have been exceeded.')
            raise ValueError("GAME_MODE must be 'singleplayer' or 'multiplayer' or 'time_mode'")
        if TRACKING_RANGE >= 2:
            self.logger.error('Error. The limits have been exceeded.')
            raise ValueError('TRACKING_RANGE must be less than or equal to 1')
        if MIN_DETECTION_CONFIDENCE > 1.0:
            self.logger.error('Error. The limits have been exceeded.')
            raise ValueError('MIN_DETECTION_CONFIDENCE must be less than 1')
        if THICKNESS_LINE > 10:
            self.logger.error('Error. The limits have been exceeded.')
            raise ValueError('THICKNESS_LINE must be less than 10')
        if BALL_SPAWN_COOLDOWN < 1:
            self.logger.error('Error. The limits have been exceeded.')
            raise ValueError('BALL_SPAWN_COOLDOWN must be more 1 second')
        if BALL_RADIUS > 200:
            self.logger.error('Error. The limits have been exceeded.')
            raise ValueError('BALL_RADIUS must be less than 200')
        if GENERATION_ATTEMPS > 500:
            self.logger.error('Error. The limits have been exceeded.')
            raise ValueError('GENERATION_ATTEMPS must be less than 500')
        if THICKNESS_TEXT > 20:
            self.logger.error('Error. The limits have been exceeded.')
            raise ValueError('THICKNESS_TEXT must be less than 20')
        if TEXT_SIZE > 3.0:
            self.logger.error('Error. The limits have been exceeded.')
            raise ValueError('TEXT_SIZE must be less than 3')
        if POINTS_PER_LEVEL > 100:
            self.logger.error('Error. The limits have been exceeded.')
            raise ValueError('POINTS_PER_LEVEL must be less than 100')
        if HITBOX_PERCENTAGES > 1.0:
            self.logger.error('Error. The limits have been exceeded.')
            raise ValueError('FITBOX_PERCENTAGES must be less 1')
        if LEVEL_UP_INCREMENT < 10:
            self.logger.error('Error. The limits have been exceeded.')
            raise ValueError('LEVEL_UP_INCREMENT must be more than 10')
        if VOLUME > 1:
            self.logger.error('Error. The limits have been exceeded.')
            raise ValueError('VOLUME must be less than 1')
        if MULTIPLIER_TIME_FOR_END > 30:
            self.logger.error('Error. The limits have been exceeded.')
            raise ValueError('MULTIPLIER_TIME_FOR_END must be less than 30')
        if not (CAMERA_INDEX in self.list_available_cameras()):
            self.logger.error('Error. The limits have been exceeded.')
            raise ValueError('CAMERA_INDEX one you specified is not suitable')
        if COMBO_MAX_TIMESTAMP > 2.0:
            self.logger.error('Error. The limits have been exceeded.')
            raise ValueError('COMBO_MAX_TIMESTAMP must be less than 2 seconds')
        if MIN_BALL_RADIUS < 30:
            self.logger.error('Error. The limits have been exceeded.')
            raise ValueError('MIN_BALL_RADIUS must be more than 30')
        if BALL_RADIUS_INCREMENT > 20:
            self.logger.error('Error. The limits have been exceeded.')
            raise ValueError('BALL_RADIUS_INCREMENT must be less than 20')
        if WEIGHTS_INCREMENT > 0.3:
            self.logger.error('Error. The limits have been exceeded.')
            raise ValueError('WEIGHTS_INCREMENT must be less than 0.3')
        if round(sum(WEIGHTS), 1) > 1.0:
            self.logger.info('Error. The limits have been exceeded.')
            raise ValueError('Sum WEIGHTS items must be equal 1.0')
        
        self.MAX_FACES_IN_MULTIPLAYER = MAX_FACES_IN_MULTIPLAYER 
        self.MULTIPLIER_TIME_FOR_END = MULTIPLIER_TIME_FOR_END
        self.COMBO_MAX_TIMESTAMP = COMBO_MAX_TIMESTAMP
        self.MIN_BALL_RADIUS = MIN_BALL_RADIUS
        self.BALL_RADIUS_INCREMENT = BALL_RADIUS_INCREMENT
        self.WEIGHTS_INCREMENT = WEIGHTS_INCREMENT
        self.multipliers_is_run = False
        self.engine = None
        self.create_engine()
        self.level = 1
        self.total_score = 0
        self.score = 0
        self.combo_counter = 1
        self.combo_counter_item = 0
        self.VOLUME = VOLUME
        self.new_cooldown = BALL_SPAWN_COOLDOWN
        self.LEVEL_UP_INCREMENT = LEVEL_UP_INCREMENT
        self.PATH_TO_SAVE_RECORD_TIME_MODE = PATH_TO_SAVE_RECORD_TIME_MODE
        self.PATH_TO_SAVE_RECORD_MULTIPLAYER_MODE = PATH_TO_SAVE_RECORD_MULTIPLAYER_MODE
        self.PATH_TO_SAVE_GAME_CONSTANTS = PATH_TO_SAVE_GAME_CONSTANTS
        self.PATH_TO_SAVE_GAME_STATS = PATH_TO_SAVE_GAME_STATS
        self.PATH_TO_SAVE_RECORD_STATS = PATH_TO_SAVE_RECORD_STATS
        self.HITBOX_PERCENTAGES = HITBOX_PERCENTAGES
        self.PATH_TO_SAVE_POP_GRAPHIC = PATH_TO_SAVE_POP_GRAPHIC
        self.NAME_POP_GRAPHIC = str(Path(self.PATH_TO_SAVE_POP_GRAPHIC).stem)
        self.PATH_TO_SAVE_LEVEL_GRAPHIC = PATH_TO_SAVE_LEVEL_GRAPHIC
        self.NAME_LEVEL_GRAPHIC = str(Path(self.PATH_TO_SAVE_LEVEL_GRAPHIC).stem)
        self.PATH_TO_SAVE_COLUMNAR_BALLS_GRAPHIC = PATH_TO_SAVE_COLUMNAR_BALLS_GRAPHIC
        self.NAME_COLUMNAR_BALLS_GRAPHIC = str(Path(self.PATH_TO_SAVE_COLUMNAR_BALLS_GRAPHIC).stem)
        self.THICKNESS_LINE = THICKNESS_LINE
        self.PATH_TO_SAVE_HEATMAP = PATH_TO_SAVE_HEATMAP
        self.NAME_POP_HEATMAP = Path(self.PATH_TO_SAVE_HEATMAP).stem
        self.PATH_TO_SAVE_POP_INTERVALS = PATH_TO_SAVE_POP_INTERVALS
        self.NAME_POP_INTERVALS = str(Path(self.PATH_TO_SAVE_POP_INTERVALS).stem)
        self.MIN_DETECTION_CONFIDENCE = MIN_DETECTION_CONFIDENCE
        self.PATH_TO_SAVE_COLUNMAR_COLOR_SCORES_GRAPHIC = PATH_TO_SAVE_COLUNMAR_COLOR_SCORES_GRAPHIC
        self.NAME_COLUMNAR_COLOR_SCORES_GRAPHIC = str(Path(self.PATH_TO_SAVE_COLUNMAR_COLOR_SCORES_GRAPHIC).stem)
        self.PATH_TO_SAVE_LEVEL_STATS = PATH_TO_SAVE_LEVEL_STATS
        self.TEXT_SIZE = TEXT_SIZE
        self.TRACKING_RANGE = TRACKING_RANGE
        self.TIME_POSITION = TIME_POSITION
        self.TOTAL_SCORE_POSITION = TOTAL_SCORE_POSITION
        self.THICKNESS_TEXT = THICKNESS_TEXT
        self.BALL_SPAWN_COOLDOWN = BALL_SPAWN_COOLDOWN
        self.SCORE_LEVEL_POSITION = SCORE_LEVEL_POSITION
        self.PATH_TO_AUDIO_LEVEL_UP_FILE = PATH_TO_AUDIO_LEVEL_UP_FILE
        self.BOOSTER_POSITION = BOOSTER_POSITION
        self.COMBO_TEXT_POSITION = COMBO_TEXT_POSITION
        self.WEIGHTS = WEIGHTS
        self.WEIGHTS = [w / sum(WEIGHTS) for w in WEIGHTS]
        self.logger.info(f"Initial WEIGHTS normalized. Sum = {sum(self.WEIGHTS):.12f}")
        self.FRAME_HEIGHT = FRAME_HEIGHT
        self.FRAME_WIDTH = FRAME_WIDTH
        self.GAME_MODE = GAME_MODE
        self.FOURCC = cv2.VideoWriter_fourcc(*'mp4v')
        self.DEAD = False
        self.point_multiplier = 1
        self.point_multiplier_time = 0
        
        try:
            self.CAP = cv2.VideoCapture(self.CAMERA_INDEX)
            if not IS_RECORD_VIDEO:
                self.CAP.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
                self.CAP.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)
            if not self.CAP.isOpened():
                raise RuntimeError("Cannot open camera")
        except Exception as e:
            self.logger.error(f'An unexpected error has occurred: {e}')
            raise RuntimeError('The camera was not open')
            
        self.PATH_TO_OUTPUT_VIDEO = PATH_TO_OUTPUT_VIDEO
        self.fps = self.CAP.get(cv2.CAP_PROP_FPS)
        if self.fps <= 0:
            self.fps = 20.0
            
        self.WRITER = None
        self.level_up = 0
        self.PATH_TO_AUDIO_BALLON_FILE = PATH_TO_AUDIO_BALLON_FILE
        self.pygame_is_not_init = True
        self.BALL_RADIUS = BALL_RADIUS
        self.GENERATION_ATTEMPS = GENERATION_ATTEMPS
        self.POINTS_PER_LEVEL = POINTS_PER_LEVEL
        self.IS_LOAD_DATA_FOR_GAME = IS_LOAD_DATA_FOR_GAME
        if self.IS_LOAD_DATA_FOR_GAME:
            self.logger.info('Opening json-file')
            self.start_time = time.time()
            self.json_game_time = 0
            self.load_json_data(state='load_stats_for_game')
            
        if self.GAME_MODE == 'multiplayer':
            self.IS_MULTIPLAYER = True
            if MAX_FACES_IN_MULTIPLAYER > 5:
                self.logger.error('Error. The limits have been exceeded.')
                raise ValueError('MAX_FACES_IN_MULTIPLAYER must be less than 5')
            self.players_faces = []
            
        if GAME_MODE == 'time_mode':
            if TIME_FOR_END_GAME > 120:
                self.logger.error('Error. The limits have been exceeded.')
                raise ValueError('TIME_FOR_END_GAME must be less than 120 seconds')
            self.TIME_FOR_END_GAME = TIME_FOR_END_GAME
            self.IS_TIME_FOR_END_GAME_MODE = True
        
        self.face = mp.solutions.face_detection
        self.face_detection = self.face.FaceDetection(
            model_selection=TRACKING_RANGE,
            min_detection_confidence=MIN_DETECTION_CONFIDENCE,
        )
        self.spawn_time = 0
        self.is_ball_in_frame = False
        self.BALL_COLORS = [
            (255, 0, 0),
            (0, 255, 0),
            (0, 0, 255),
            (0, 255, 255),
            (255, 255, 255),
            (255, 0, 255),
            (0, 0, 0),
            (203, 192, 255),
            (255, 255, 0)
        ]
        self.COLORS_TO_SCORE = {
            (255, 0, 0): COLORS_TO_SCORE[0],
            (0, 255, 0): COLORS_TO_SCORE[1],
            (0, 0, 255): COLORS_TO_SCORE[2],
            (0, 255, 255): COLORS_TO_SCORE[3],
            (255, 255, 255): COLORS_TO_SCORE[4],
            (255, 0, 255): COLORS_TO_SCORE[5],
            (0, 0, 0): COLORS_TO_SCORE[6],
            (203, 192, 255): COLORS_TO_SCORE[7],
            (255, 255, 0): COLORS_TO_SCORE[8]
        }
        self.COLOR_TO_NAME_COLOR = {
            (255, 0, 0): 'blue',
            (0, 255, 0): 'green',
            (0, 0, 255): 'red',
            (0, 255, 255): 'yellow',
            (255, 255, 255): 'white',
            (255, 0, 255): 'purple',
            (0, 0, 0): 'black',
            (203, 192, 255): 'pink',
            (255, 255, 0): 'cyan'
        }
        self.ball_position = None
        self.ball_color = None
        self.THICKNESS_BALL = -1
        self.new_level = 0
        self.balls_popped = 0
        self.drawing_canvas = None
        if not IS_LOAD_DATA_FOR_GAME:
            self.start_time = time.time()
        self.data_graphic_pop = []
        self.popped_colors = []
        self.level_stats = {}
        self.logger.info(f'GAME_MODE: {self.GAME_MODE}, IS_MULTIPLAYER: {self.IS_MULTIPLAYER}')
        self.logger.info('The game has been initialized')
        
    def get_monitor_size(self) -> tuple[int, int]:
        """Получаем размер монитора и сравниваем его с пользовательскими константами"""
        monitor = get_monitors()
        self.logger.info('We get the monitors and compare the size')
        
        main_monitor = monitor[self.CAMERA_INDEX]
        WIDTH = main_monitor.width
        HEIGHT = main_monitor.height
        
        return WIDTH, HEIGHT
    
    def list_available_cameras(self, max_test=5) -> list | None:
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
        return available
    
    def play_sound(self, state: str='ballon_boom') -> None:
        """Играем звуки в зависимости от state"""
        try:
            if self.pygame_is_not_init:
                self.logger.info('Initializing pygame for audio playback')
                pygame.mixer.init()
                self.pygame_is_not_init = False
            if state == 'ballon_boom':
                self.logger.info('Playing the sound of a burst balloon')
                sound = pygame.mixer.Sound(self.PATH_TO_FOLDER_FOR_STORING_SOUNDS / self.PATH_TO_AUDIO_BALLON_FILE)
                sound.set_volume(self.VOLUME)
                sound.play()
            if state == 'level_up':
                self.logger.info('Playing the level-up sound')
                sound = pygame.mixer.Sound(self.PATH_TO_FOLDER_FOR_STORING_SOUNDS / self.PATH_TO_AUDIO_LEVEL_UP_FILE)
                sound.set_volume(self.VOLUME)
                sound.play()
            if state == 'bomb_boom':
                self.logger.info('Ops. You exploded')
                sound = pygame.mixer.Sound(self.PATH_TO_FOLDER_FOR_STORING_SOUNDS / self.PATH_TO_AUDIO_BOOM_BOMB_FILE)
                sound.set_volume(1)
                sound.play()
        except Exception as e:
            self.logger.warning(f'The sound could not be played. Pygame error: {e}')
            
    def get_logger(self) -> any:
        """Настраиваем логгер для игры"""
        logging.basicConfig(
            level=logging.DEBUG,
            format='%(asctime)s - %(levelname)s - %(name)s - %(message)s',
            handlers=[
                logging.FileHandler(self.GAME_DATA_DIR / self.PATH_MODE / "game.log", encoding='utf-8', mode='w'), 
                logging.StreamHandler() 
            ]
        )
        logger = logging.getLogger(self.LOGGER_NAME)
        logger.info('The logger has been created')
        return logger
    
    def create_engine(self) -> None:
        if self.load_engine():
            return None

        if self.SEED is None:
            self.engine = np.random.default_rng()
            self.logger.info('Numpy engine has been created with random SEED')
        else:
            self.engine = np.random.default_rng(seed=self.SEED)
            self.logger.info(f'Numpy engine has been created with SEED: {self.SEED}')
            
        return None
            
    def load_engine(self) -> bool:
        if self.IS_LOAD_NUMPY_ENGINE:
            try:
                path_to_save_engine = Path(self.GAME_DATA_DIR / self.PATH_MODE / self.PATH_TO_SAVE_ENGINE)
                with open(path_to_save_engine, 'rb') as eng_state:
                    self.engine = pkl.load(eng_state)  
                    self.logger.info(f'The engine state has been loaded from file: {path_to_save_engine}')
                    return True
            except Exception as e:
                self.logger.info(f'Error: {e}')
                return False
        else:
            return False
            
    def save_engine(self) -> None:
        path_to_save_engine = Path(self.GAME_DATA_DIR / self.PATH_MODE / self.PATH_TO_SAVE_ENGINE)
        with open(path_to_save_engine, 'wb') as eng_state:
            pkl.dump(self.engine, eng_state)
            
        self.logger.info(f'The Numpy engine has been saved in file: {path_to_save_engine}')
        return None     
        
    def save_seed(self) -> None:
        path_to_save_seed = Path(self.GAME_DATA_DIR / self.PATH_MODE / self.PATH_TO_SAVE_NUMPY_SEED)
        with open(path_to_save_seed, 'w') as f:
            if self.SEED is None:
                f.write('None')
                self.logger.info(f'SEED has been saved as "None" in file: {path_to_save_seed}')
            else:
                f.write(str(self.SEED))
                self.logger.info(f'SEED has been saved as {self.SEED} in file: {path_to_save_seed}')
                
        return None
    
    def load_seed(self) -> None:
        if self.IS_LOAD_NUMPY_SEED:
            path_to_save_seed= Path(self.GAME_DATA_DIR / self.PATH_MODE / self.PATH_TO_SAVE_NUMPY_SEED)
            try:
                with open(path_to_save_seed, 'r') as f:
                    line = f.readline().strip()
                    if line == 'None':
                        self.SEED = None
                    else:
                        self.SEED = int(line)
                    return None
            except Exception as e:
                self.logger.info(f'Error: {e}')
                return None
        return None
    
    def _generate_ball_candidate(self, avoid_face: dict, frame_shape: tuple[int, int, int]) -> tuple[int, int] | None:
        """Генерирует шар, избегая ТОЛЬКО указанного лица (для инициализации кандидата)."""
        h, w = frame_shape[:2]
        x_f, y_f = avoid_face['x'], avoid_face['y']
        w_f, h_f = avoid_face['width'], avoid_face['height']

        for _ in range(self.GENERATION_ATTEMPS):
            bx = self.engine.integers(self.BALL_RADIUS, w - self.BALL_RADIUS)
            by = self.engine.integers(self.BALL_RADIUS, h - self.BALL_RADIUS)

            closest_x = np.clip(bx, x_f, x_f + w_f)
            closest_y = np.clip(by, y_f, y_f + h_f)
            dist = np.hypot(bx - closest_x, by - closest_y)

            if dist > self.BALL_RADIUS + 10:
                return (bx, by)
        return None
    
    def get_ball_in_multiplayer(self, frame_shape: tuple[int, int, int]) -> bool | None:
        """
        Пытается сгенерировать ОДИН шар, безопасный для ВСЕХ лиц.
        Возвращает True, если шар успешно создан и сохранён в self.
        """
        if self.level > 3:
            self.is_ball_in_frame = False
        
        if self.is_ball_in_frame:
            return False

        current_time = time.time()
        if current_time - self.spawn_time <= self.new_cooldown:
            return False

        faces = self.players_faces
        if not faces:
            return False

        for attempt in range(self.GENERATION_ATTEMPS):
            candidates = []
            for face in faces:
                cand = self._generate_ball_candidate(face, frame_shape)
                if cand is None:
                    break 
                candidates.append(cand)
            else:
                for ball_pos in candidates:
                    bx, by = ball_pos
                    safe = True
                    for face in faces:
                        x, y = face['x'], face['y']
                        w, h = face['width'], face['height']
                        closest_x = np.clip(bx, x, x + w)
                        closest_y = np.clip(by, y, y + h)
                        dist = np.hypot(bx - closest_x, by - closest_y)
                        if dist <= self.BALL_RADIUS:
                            safe = False
                            break
                    if safe:
                        self.ball_position = (bx, by)
                        self.ball_color = tuple(self.engine.choice(self.BALL_COLORS, p=self.WEIGHTS).tolist())
                        ball_color = self.COLOR_TO_NAME_COLOR[self.ball_color]
                        if self.level < 2:
                            while ball_color in ('black', 'cyan', 'pink'):
                                self.ball_color = tuple(self.engine.choice(self.BALL_COLORS, p=self.WEIGHTS).tolist())
                                ball_color = self.COLOR_TO_NAME_COLOR[self.ball_color]
                        if self.level < 4:
                            while ball_color == 'black':
                                self.ball_color = tuple(self.engine.choice(self.BALL_COLORS, p=self.WEIGHTS).tolist())
                                ball_color = self.COLOR_TO_NAME_COLOR[self.ball_color]
                        if self.multipliers_is_run and (ball_color == 'cyan' or ball_color == 'pink') and self.level >= 2:
                            while ball_color == 'cyan' or ball_color == 'pink':
                                self.ball_color = tuple(self.engine.choice(self.BALL_COLORS, p=self.WEIGHTS).tolist())
                                ball_color = self.COLOR_TO_NAME_COLOR[self.ball_color]
                        self.spawn_time = current_time
                        self.is_ball_in_frame = True
                        self.logger.info(f"Safe ball found at {bx}, {by} on attempt {attempt}")
                        return True

        self.logger.warning("Failed to generate any safe ball after all attempts")
        return False
    
    def get_ball(self, bbox_face: tuple[int, int, int, int], frame_shape: tuple[int, int, int]) -> None:
        """Получаем новый шарик и сохраняем его позицию"""
        current_time = time.time()
        if self.level > 3:
            self.is_ball_in_frame = False
        
        if not self.is_ball_in_frame and current_time - self.spawn_time > self.new_cooldown:
            self.logger.info('Generating the position of the new ball')
            frame_height, frame_width = frame_shape[:2]
            
            x_face, y_face, width_face, height_face = bbox_face
            
            for _ in range(self.GENERATION_ATTEMPS):  
                ball_x = self.engine.integers(self.BALL_RADIUS, frame_width - self.BALL_RADIUS)
                ball_y = self.engine.integers(self.BALL_RADIUS, frame_height - self.BALL_RADIUS)

                closest_x = np.clip(ball_x, x_face, x_face + width_face)
                closest_y = np.clip(ball_y, y_face, y_face + height_face)
                distance = np.sqrt((ball_x - closest_x)**2 + (ball_y - closest_y)**2)

                if distance > self.BALL_RADIUS + 10:
                    self.ball_position = (ball_x, ball_y)
                    self.ball_color = tuple(self.engine.choice(self.BALL_COLORS, p=self.WEIGHTS).tolist())
                    ball_color = self.COLOR_TO_NAME_COLOR[self.ball_color]
                    if self.level < 2:
                        while ball_color in ('black', 'cyan', 'pink'):
                            self.ball_color = tuple(self.engine.choice(self.BALL_COLORS, p=self.WEIGHTS).tolist())
                            ball_color = self.COLOR_TO_NAME_COLOR[self.ball_color]
                    if self.level < 4:
                        while ball_color == 'black':
                            self.ball_color = tuple(self.engine.choice(self.BALL_COLORS, p=self.WEIGHTS).tolist())
                            ball_color = self.COLOR_TO_NAME_COLOR[self.ball_color]
                    if self.multipliers_is_run and (ball_color == 'cyan' or ball_color == 'pink') and self.level >= 2:
                        while ball_color == 'cyan' or ball_color == 'pink':
                            self.ball_color = tuple(self.engine.choice(self.BALL_COLORS, p=self.WEIGHTS).tolist())
                            ball_color = self.COLOR_TO_NAME_COLOR[self.ball_color]                                                
                    self.spawn_time = current_time
                    self.is_ball_in_frame = True
    
    def is_touch_ball(self, bbox_face: tuple[int, int, int, int], game_time: int=1) -> bool:
        """Проверяем колизию шарика с хитбоксом лица"""
        if self.ball_position is None:
            return False

        x_ball, y_ball = self.ball_position
        x_face, y_face, w_face, h_face = bbox_face

        closest_x = np.clip(x_ball, x_face, x_face + w_face)
        closest_y = np.clip(y_ball, y_face, y_face + h_face)

        distance = np.sqrt((x_ball - closest_x)**2 + (y_ball - closest_y)**2)

        if distance <= self.BALL_RADIUS:
            ball_score = self.COLORS_TO_SCORE[self.ball_color]
            if ball_score == 'dead' and self.level >= 4:
                self.DEAD = True
                self.balls_popped += 1 
                self.is_ball_in_frame = False
                self.logger.info(f'Popping the balloon. Score: +{ball_score}')
                self.data_graphic_pop.append({
                    'timestamp': round(game_time),
                    'total_score': self.total_score,
                    'level': self.level
                })
                self.popped_colors.append({
                    'ball_color': self.COLOR_TO_NAME_COLOR[self.ball_color],
                    'points_per_ball': ball_score,
                    'timestamp': round(game_time),
                    'ball_x': self.ball_position[0],
                    'ball_y': self.ball_position[1]
                })
                self.get_combo()
                self.ball_position = None
                self.logger.info('I am entering data for plotting')
                return True
            
            if ball_score == '2X' and self.level >= 2:
                self.point_multiplier = 2
                self.point_multiplier_time = time.time()
                self.multipliers_is_run = True
                self.play_sound()
                self.balls_popped += 1 
                self.is_ball_in_frame = False
                self.logger.info(f'Popping the balloon. Score: +{ball_score}')
                self.data_graphic_pop.append({
                    'timestamp': round(game_time),
                    'total_score': self.total_score,
                    'level': self.level
                })
                self.popped_colors.append({
                    'ball_color': self.COLOR_TO_NAME_COLOR[self.ball_color],
                    'points_per_ball': 0,
                    'timestamp': round(game_time),
                    'ball_x': self.ball_position[0],
                    'ball_y': self.ball_position[1]
                })
                self.get_combo()
                self.ball_position = None
                self.logger.info('I am entering data for plotting')
                return True
                
            if ball_score == '3X' and self.level >= 2:
                self.point_multiplier = 3
                self.point_multiplier_time = time.time()
                self.multipliers_is_run = True
                self.play_sound()
                self.balls_popped += 1 
                self.is_ball_in_frame = False
                self.logger.info(f'Popping the balloon. Score: +{ball_score}')
                self.data_graphic_pop.append({
                    'timestamp': round(game_time),
                    'total_score': self.total_score,
                    'level': self.level
                })
                self.popped_colors.append({
                    'ball_color': self.COLOR_TO_NAME_COLOR[self.ball_color],
                    'points_per_ball': 0,
                    'timestamp': round(game_time),
                    'ball_x': self.ball_position[0],
                    'ball_y': self.ball_position[1]
                })
                self.get_combo()
                self.ball_position = None
                self.logger.info('I am entering data for plotting')
                return True
            
            points = (ball_score + self.combo_counter / 10) * self.point_multiplier
            score = self.score + np.ceil(points * 10) / 10
            total_score = self.total_score + np.ceil(points * 10) / 10
            self.score = score
            self.total_score = total_score
            if self.update_level(game_time):
                self.play_sound('level_up')
            else:
                self.play_sound()
            self.balls_popped += 1 
            self.is_ball_in_frame = False
            self.logger.info(f'Popping the balloon. Score: +{ball_score}')
            self.data_graphic_pop.append({
                'timestamp': round(game_time),
                'total_score': self.total_score,
                'level': self.level
            })
            self.popped_colors.append({
                'ball_color': self.COLOR_TO_NAME_COLOR[self.ball_color],
                'points_per_ball': ball_score * self.point_multiplier,
                'timestamp': round(game_time),
                'ball_x': self.ball_position[0],
                'ball_y': self.ball_position[1]
            })
            self.get_combo()
            self.ball_position = None
            self.logger.info('I am entering data for plotting')
            return True
        return False
    
    def get_combo(self) -> None:
        if self.combo_counter_item >= 1:
            past_timestamp = self.popped_colors[self.combo_counter_item - 1]['timestamp']
            actual_timestamp = self.popped_colors[-1]['timestamp']
            if actual_timestamp - past_timestamp <= self.COMBO_MAX_TIMESTAMP:
                self.combo_counter += 1
            else:
                self.combo_counter = 1
        self.combo_counter_item += 1
    
    def detect_face(self, frame) -> tuple[int, int, int, int]:
        """Обнаруживаем лицо и возвращаем уменьшенный bounding box (hitbox лица)"""
        try:
            if self.IS_MULTIPLAYER:
                self.players_faces = []
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = self.face_detection.process(rgb)
            image_bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
        
            if results.detections:
                detections = results.detections[:1] 
                if self.IS_MULTIPLAYER:
                    detections = results.detections[:self.MAX_FACES_IN_MULTIPLAYER]
                for _, detection in enumerate(detections):
                    bbox = detection.location_data.relative_bounding_box
                    h, w, _ = image_bgr.shape
                    x = int(bbox.xmin * w)
                    y = int(bbox.ymin * h)
                    width = int(bbox.width * w)
                    height = int(bbox.height * h)
                
                    margin_x = int(width * self.HITBOX_PERCENTAGES)
                    margin_y = int(height * self.HITBOX_PERCENTAGES)
                
                    x = x + margin_x
                    y = y + margin_y
                    width = width - 2 * margin_x
                    height = height - 2 * margin_y
                    
                    if self.IS_MULTIPLAYER:
                        self.players_faces.append({
                            'x': x,
                            'y': y,
                            'width': width,
                            'height': height
                        })
                    else:
                        return x, y, width, height
        except Exception as e:
            self.logger.error(f'An unexpected error has occurred: {e}')
            return None
        
    def load_json_data(self, game_time: int=1, state: str='load_stats_in_json') -> None:
        """Записываем всю статистику игры в json файл и выгружаем всю статистику из файла для игры"""
        try:
            if state == 'load_stats_in_json':
                json_file = self.GAME_DATA_DIR / self.PATH_MODE / self.PATH_TO_SAVE_GAME_STATS
                game_data = {
                    'total_score': self.total_score,
                    'time': round(game_time),
                    'level': self.level,
                    'score': self.score,
                    'POINTS_PER_LEVEL': self.POINTS_PER_LEVEL,
                    'game_mode': self.GAME_MODE
                    }
                json_file.write_text(json.dumps(game_data, ensure_ascii=False, indent=4), encoding='utf-8')
                self.logger.info('The game statistics are recorded in a file')
            
                level_stats_path = self.GAME_DATA_DIR / self.PATH_MODE / self.PATH_TO_SAVE_LEVEL_STATS
                level_stats_path.write_text(json.dumps(self.level_stats, ensure_ascii=False, indent=4), encoding='utf-8')
                self.logger.info(f'The level statistics were written to a file: {level_stats_path}')
                return None
            
            if state == 'load_stats_for_game':
                self.logger.info('I am starting to download statistics from the last game.')
                json_file = self.GAME_DATA_DIR / self.PATH_MODE / self.PATH_TO_SAVE_GAME_STATS
                if json_file.exists():
                    game_data = json.loads(json_file.read_text(encoding='utf-8'))
                    self.total_score = game_data['total_score']
                    self.json_game_time = game_data['time']
                    self.level = game_data['level']
                    self.score = game_data['score'] 
                    self.POINTS_PER_LEVEL = game_data['POINTS_PER_LEVEL']
                    
                    self.logger.info(f'Your GAME_MODE has been changed from {self.GAME_MODE} to {game_data["game_mode"]}')
                    self.GAME_MODE = game_data['game_mode']
                    
                    elapsed = game_data.get('time', 0)
                    self.start_time = time.time() - elapsed

                    if self.level > 2:
                        self.new_cooldown = float(self.BALL_SPAWN_COOLDOWN) - (self.level / 10) + 0.2
                        self.new_cooldown = max(0.2, self.new_cooldown)
                    else:
                        self.new_cooldown = self.BALL_SPAWN_COOLDOWN

                    self.is_ball_in_frame = False
                    self.ball_position = None
                    self.spawn_time = time.time()
                    
                    self.logger.info(f"Game restored: level={self.level}, score={self.score}, total={self.total_score}")
                    self.logger.info(f'New cooldown has become: {self.new_cooldown}')
                    self.logger.info(f'New POINTS_PER_LEVEL has become: {self.POINTS_PER_LEVEL}')
                    self.logger.info('Statistics are loaded into variables')
                return None
                    
        except (OSError, json.JSONDecodeError, ValueError) as e:
            self.logger.error(f"Failed to load or parse JSON: {e}")
            return None
        
    def get_time(self) -> float:
        return time.time() - self.start_time
    
    def update_level(self, game_time: int) -> bool:
        """Обновляет уровень в зависимости от текущего счёта."""
        if self.score >= self.POINTS_PER_LEVEL:
            while self.score >= self.POINTS_PER_LEVEL:
                self.logger.info('I update the level and reset self.score')
                self.level_stats[f'Level_{self.level}'] = {
                    'time': game_time,
                    'balls_popped': self.balls_popped,
                    'total_score': self.total_score
                }
                self.level += 1
                self.score -= self.POINTS_PER_LEVEL
                self.POINTS_PER_LEVEL += self.LEVEL_UP_INCREMENT
                self.logger.info(f'The number of shackles required to advance to the next level has increased: {self.POINTS_PER_LEVEL}')
                if self.level > 2:
                    for i in range(len(self.WEIGHTS)):
                        if i == 6:
                            self.WEIGHTS[i] = min(0.5, self.WEIGHTS[i] + self.WEIGHTS_INCREMENT)
                        else:
                            self.WEIGHTS[i] = self.get_new_weight(self.WEIGHTS[i])

                    total = sum(self.WEIGHTS)
                    if total <= 0:
                        self.logger.warning("All weights became zero! Resetting to uniform.")
                        self.WEIGHTS = [1.0 / len(self.WEIGHTS)] * len(self.WEIGHTS)
                    else:
                        self.WEIGHTS = [w / total for w in self.WEIGHTS]

                    self.logger.info(f'New normalized weights: {self.WEIGHTS}')
                    self.BALL_RADIUS = self.new_ball_radius()
                    self.logger.info(f'New ball radius: {self.BALL_RADIUS}')
                    self.new_cooldown = float(self.BALL_SPAWN_COOLDOWN) - (self.level / 10) + 0.2
                    self.new_cooldown = max(0.2, self.new_cooldown)
                    if self.new_cooldown >= 0.2:
                        self.logger.info(f'Level up! New new_cooldown: {self.new_cooldown}')
            else:
                return True
        # добавить уменьшение уровня 
        else:
            return False
        
    def new_ball_radius(self) -> int:
        return int(max(self.MIN_BALL_RADIUS, self.BALL_RADIUS - self.BALL_RADIUS_INCREMENT))
    
    def get_new_weight(self, weight_element: float) -> float:
        return max(0.001, weight_element - self.WEIGHTS_INCREMENT)
    
    def create_json_with_game_constants(self) -> None:
        game_constants_json = self.GAME_DATA_DIR / self.PATH_MODE / self.PATH_TO_SAVE_GAME_CONSTANTS
        constants_data = {
            'PATH_TO_OUTPUT_VIDEO': {
                'type': 'str',
                'default': 'output_video_game.mp4',
                'in_your_game': self.PATH_TO_OUTPUT_VIDEO,
                'description': 'Path to save the video recording that will be made while you are playing the game'
            },
            'PATH_TO_AUDIO_BALLON_FILE': {
                'type': 'str',
                'default': 'ballon_boom.mp3',
                'in_your_game': self.PATH_TO_AUDIO_BALLON_FILE,
                'description': 'The path to the sound of a popping balloon'
            },
            'PATH_TO_AUDIO_LEVEL_UP_FILE': {
                'type': 'str',
                'default': 'level_up_sound.mp3',
                'in_your_game': self.PATH_TO_AUDIO_LEVEL_UP_FILE,
                'description': 'The path to the level-up sound'
            },
            'PATH_TO_FOLDER_FOR_STORING_JSON': {
                'type': 'str',
                'default': 'game_logs',
                'in_tour_game': self.PATH_TO_FOLDER_FOR_STORING_JSON,
                'description': 'Folder for storing statistics, saved games, records, and logs' 
            },
            'PATH_TO_SAVE_COLUNMAR_COLOR_SCORES_GRAPHIC': {
                'type': 'str',
                'default': 'graphics',
                'in_your_game': self.GAME_GRAPHICS_DIR,
                'description': 'Folder for storing graphics'
            },
            'PATH_TO_SAVE_GAME_STATS': {
                'type': 'str',
                'default': 'stats_game.json',
                'in_your_game': self.PATH_TO_SAVE_GAME_STATS,
                'description': 'The file path for recording statistics of the last game'
            },
            'PATH_TO_SAVE_RECORD_STATS': {
                'type': 'str',
                'default': 'record_stats.json',
                'in_your_game': self.PATH_TO_SAVE_RECORD_STATS,
                'description': 'Path to the file for recording the statistics of a record-breaking game'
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
                'in_your_game': self.PATH_TO_SAVE_POP_GRAPHIC,
                'description': 'The path to the game statistics graph file'
            },
            'PATH_TO_SAVE_LEVEL_GRAPHIC': {
                'type': 'str',
                'default': 'level_vs_time.png',
                'in_your_game': self.PATH_TO_SAVE_LEVEL_GRAPHIC,
                'description': 'The path to the game statistics graph file'
            },
            'PATH_TO_SAVE_COLUMNAR_BALLS_GRAPHIC': {
                'type': 'str',
                'default': 'columnar_balls_graphic.png',
                'in_your_game': self.PATH_TO_SAVE_COLUMNAR_BALLS_GRAPHIC,
                'description': 'The path to the game statistics graph file'
            },
            'PATH_TO_SAVE_COLUNMAR_COLOR_SCORES_GRAPHIC': {
                'type': 'str',
                'default': 'points_by_color.png',
                'in_your_game': self.PATH_TO_SAVE_COLUNMAR_COLOR_SCORES_GRAPHIC,
                'description': 'The path to the game statistics graph file'
            },
            'PATH_TO_SAVE_POP_INTERVALS': {
                'type': 'str',
                'default': 'pop_intervals.png',
                'in_your_game': self.PATH_TO_SAVE_POP_INTERVALS,
                'description': 'The path to the game statistics graph file'
            },
            'PATH_TO_SAVE_LEVEL_STATS': {
                'type': 'str',
                'default': 'level_stats.json',
                'in_your_game': self.PATH_TO_SAVE_LEVEL_STATS,
                'description': 'Path to the file to save statistics when you reach a new level'
            },
            'PATH_TO_SAVE_HEATMAP': {
                'type': 'str',
                'default': 'pop_heatmap.png',
                'in_your_game': self.PATH_TO_SAVE_HEATMAP,
                'description': 'Path to the file where the balls were spawned'
            },
            'GAME_MODE': {
                'type': 'str',
                'default': 'singleplayer',
                'in_your_game': self.GAME_MODE,
                'description': 'Game mode: singleplayer or multiplayer'
            },
            'LOGGER_NAME': {
                'type': 'str',
                'default': 'GAME_LOG',
                'in_your_game': self.LOGGER_NAME,
                'description': 'Name for the logger'  
            },
            'CAMERA_INDEX': {
                'type': 'int',
                'default': 0,
                'in_your_game': self.CAMERA_INDEX,
                'description': 'It shows which monitor to use for video recording'
            },
            'FRAME_WIDTH': {
                'type': 'int',
                'default': 1200,
                'in_your_game': self.FRAME_WIDTH,
                'description': 'Used together with FRAME_HEIGHT to set the size of the camera'
            },
            'FRAME_HEIGHT': {
                'type': 'int',
                'default': 700,
                'in_your_game': self.FRAME_HEIGHT,
                'description': 'Used together with FRAME_WIDTH to set the size of the camera'
            },
            'TRACKING_RANGE': {
                'type': 'int',
                'default': 1,
                'in_your_game': self.TRACKING_RANGE,
                'description': 'Face detection range (0 - close, 1 - far)'
            },
            'MIN_DETECTION_CONFIDENCE': {
                'type': 'float',
                'default': 0.6,
                'in_your_game': self.MIN_DETECTION_CONFIDENCE,
                'description': 'The minimum confidence threshold for facial recognition'
            },
            'THICKNESS_LINE': {
                'type': 'int',
                'default': 2,
                'in_your_game': self.THICKNESS_LINE,
                'description': "The thickness of the face's hitbox line"
            },
            'BALL_SPAWN_COOLDOWN': {
                'type': 'int',
                'default': 1,
                'in_your_game': self.BALL_SPAWN_COOLDOWN,
                'description': 'A small delay between the spawning of the balls'
            },
            'BALL_RADIUS': {
                'type': 'int',
                'default': 100,
                'in_your_game': self.BALL_RADIUS,
                'description': 'Responsible for the size of the ball'
            },
            'GENERATION_ATTEMPS': {
                'type': 'int',
                'default': 100,
                'in_your_game': self.GENERATION_ATTEMPS,
                'description': 'The number of attempts to successfully generate a ball'
            },
            'THICKNESS_TEXT': {
                'type': 'int',
                'default': 4,
                'in_your_game': self.THICKNESS_TEXT,
                'description': 'The thickness of the text displayed on a single frame'
            },
            'TEXT_SIZE': {
                'type': 'float',
                'default': 1.2,
                'in_your_game': self.TEXT_SIZE,
                'description': 'The size of the text displayed on a single frame'
            },
            'TOTAL_SCORE_POSITION': {
                'type': 'tuple[int, int]',
                'default': (10, 30),
                'in_your_game': self.TOTAL_SCORE_POSITION,
                'description': 'Sets the position for the total_score field'
            },
            'TIME_POSITION': {
                'type': 'tuple[int, int]',
                'default': (10, 70),
                'in_your_game': self.TIME_POSITION,
                'description': 'Sets the position for the time field'
            },
            'SCORE_LEVEL_POSITION': {
                'type': 'tuple[int, int]',
                'default': (10, 110),
                'in_your_game': self.SCORE_LEVEL_POSITION,
                'description': 'Sets the position for the level field'
            },
            'POINTS_PER_LEVEL': {
                'type': 'int',
                'default': 30,
                'in_your_game': self.POINTS_PER_LEVEL,
                'description': 'The number of points to reach a new level'
            },
            'LEVEL_UP_INCREMENT': {
                'type': 'int',
                'default': 15,
                'in_your_game': self.LEVEL_UP_INCREMENT,
                'description': 'Makes it more difficult to progress to each new level by adding a certain number of points to the POINTS_PER_LEVEL constant'
            },
            'IS_LOAD_DATA_FOR_GAME': {
                'type': 'bool',
                'default': False,
                'in_your_game': self.IS_LOAD_DATA_FOR_GAME,
                'description': 'A flag that determines whether to load the saved data from the last game'
            },
            'HITBOX_PERCENTAGES': {
                'type': 'float',
                'default': 0.2,
                'in_your_game': self.HITBOX_PERCENTAGES,
                'description': 'The percentage by which the face will be reduced'
            },
            'WEIGHTS': {
                'type': 'list[int, int, int, int, int, int]',
                'default': [50, 30, 50, 15, 5, 1],
                'in_your_game': self.WEIGHTS,
                'description': 'It is used to set the odds of a certain color ball falling out.'
            },
            'MAX_FACES_IN_MULTIPLAYER': {
                'type': 'int',
                'default': 3, 
                'in_your_game': self.MAX_FACES_IN_MULTIPLAYER,
                'description': 'Maximum number of faces tracked in multiplayer mode'
            },
            'IS_RECORD_VIDEO': {
                'type': 'bool',
                'default': 'False',
                'in_your_game': self.IS_RECORD_VIDEO,
                'description': 'Whether to record gameplay video'
            }
        }
        game_constants_json.write_text(json.dumps(constants_data, ensure_ascii=False, indent=4), encoding='utf-8')
        self.logger.info(f'Constants are saved to a file: {game_constants_json}')
        
    def is_new_record_singleplayer_mode(self, game_time: int=1) -> None:
        """Сохраняем рекорд в singleplayer режиме"""
        path_to_record_file = self.GAME_DATA_DIR / self.PATH_MODE / self.PATH_TO_SAVE_RECORD_STATS
        if path_to_record_file.exists():
            record_game_data = json.loads(path_to_record_file.read_text(encoding='utf-8'))
            record_total_score = record_game_data['total_score']
            if record_total_score < self.total_score:
                new_record_game_data = {
                    'total_score': self.total_score,
                    'time': game_time,
                    'level': self.level,
                    'score': self.score,
                    'POINTS_PER_LEVEL': self.POINTS_PER_LEVEL,
                    'game_mode': self.GAME_MODE
                }
                path_to_record_file.write_text(json.dumps(new_record_game_data, ensure_ascii=False, indent=4), encoding='utf-8')
                self.logger.info('A new record in singleplayer mode has been recorded')
            else:
                self.logger.info(f'No new record in singleplayer mode has been set. Record_total_score: {record_total_score} > Total_score: {self.total_score}')
        else:
            first_record_game_data = {
                'total_score': self.total_score,
                'time': game_time,
                'level': self.level,
                'score': self.score,
                'POINTS_PER_LEVEL': self.POINTS_PER_LEVEL,
                'game_mode': self.GAME_MODE
            }
            path_to_record_file.write_text(json.dumps(first_record_game_data, ensure_ascii=False, indent=4), encoding='utf-8')
            self.logger.info('The record file in singleplayer mode has been created')
            
    def is_new_record_time_mode(self, game_time: int) -> None:
        """Сохраняем рекорд в time_mode режиме"""
        path_to_record_time_mode = self.GAME_DATA_DIR / self.PATH_MODE / self. self.PATH_TO_SAVE_RECORD_TIME_MODE
        if path_to_record_time_mode.exists():
            record_data_time_mode = json.loads(path_to_record_time_mode.read_text(encoding='utf-8'))
            record_total_score = record_data_time_mode['total_score']
            if record_total_score < self.total_score:
                new_record_game_data = {
                    'total_score': self.total_score,
                    'time': game_time,
                    'level': self.level,
                    'score': self.score,
                    'POINTS_PER_LEVEL': self.POINTS_PER_LEVEL,
                    'game_mode': self.GAME_MODE
                }
                path_to_record_time_mode.write_text(json.dumps(new_record_game_data, ensure_ascii=False, indent=4), encoding='utf-8')
                self.logger.info('A new record in time mode has been recorded')
            else:
                self.logger.info(f'No new record in time mode has been set. Record_total_score: {record_total_score} > Total_score: {self.total_score}')
        else:
            first_time_mode_record_data = {
                'total_score': self.total_score,
                'time': game_time,
                'level': self.level,
                'score': self.score,
                'POINTS_PER_LEVEL': self.POINTS_PER_LEVEL,
                'game_mode': self.GAME_MODE
            }
            path_to_record_time_mode.write_text(json.dumps(first_time_mode_record_data, ensure_ascii=False, indent=4), encoding='utf-8')
            self.logger.info('The record file in time_mode has been created')
                
    def is_new_record_multiplayer_mode(self, game_time: int) -> None:
        """Сохраняем рекорд в multiplayer режиме"""
        path_to_record_multiplayer_mode = self.GAME_DATA_DIR / self.PATH_MODE / self.PATH_TO_SAVE_RECORD_MULTIPLAYER_MODE
        if path_to_record_multiplayer_mode.exists():
            record_data_multiplayer_mode = json.loads(path_to_record_multiplayer_mode.read_text(encoding='utf-8'))
            record_total_score = record_data_multiplayer_mode['total_score']
            if record_total_score < self.total_score:
                new_record_game_data = {
                    'total_score': self.total_score,
                    'time': game_time,
                    'level': self.level,
                    'score': self.score,
                    'POINTS_PER_LEVEL': self.POINTS_PER_LEVEL,
                    'game_mode': self.GAME_MODE
                }
                path_to_record_multiplayer_mode.write_text(json.dumps(new_record_game_data, ensure_ascii=False, indent=4), encoding='utf-8')
                self.logger.info('A new record in multiplayer mode has been recorded')
            else:
                self.logger.info(f'No new record in multiplayer mode has been set. Record_total_score: {record_total_score} > Total_score: {self.total_score}')
        else:
            first_multiplayer_mode_record_data = {
                'total_score': self.total_score,
                'time': game_time,
                'level': self.level,
                'score': self.score,
                'POINTS_PER_LEVEL': self.POINTS_PER_LEVEL,
                'game_mode': self.GAME_MODE
            }
            path_to_record_multiplayer_mode.write_text(json.dumps(first_multiplayer_mode_record_data, ensure_ascii=False, indent=4), encoding='utf-8')
            self.logger.info('The record file in multiplayer mode has been created')
            
    def is_path_mode(self, mode: str) -> None:
        if mode == 'singleplayer':
            self.PATH_MODE = self.PATHS_FOR_STORING_GAME_MODES_STATS[1]
        if mode == 'multiplayer':
            self.PATH_MODE = self.PATHS_FOR_STORING_GAME_MODES_STATS[0]
        if mode == 'time_mode':
            self.PATH_MODE = self.PATHS_FOR_STORING_GAME_MODES_STATS[2]
    
    def create_graphics(self, graphic_type=None) -> None:
        """Строим графики по самым разным данным для визуализации статистики игры"""
        if graphic_type is None:
            graphic_type = self.NAME_POP_GRAPHIC
        try:
            if graphic_type == self.NAME_POP_GRAPHIC:
                if len(self.data_graphic_pop) < 2:
                    self.logger.warning("Not enough data for the graph")
                    return
            
                timestamps = []
                scores = []
                for data in self.data_graphic_pop:
                    timestamp = data['timestamp']
                    score = data['total_score']
                    timestamps.append(timestamp)
                    scores.append(score)
                        
                plt.figure(figsize=(10, 6))
                plt.plot(timestamps, scores, marker='o', linestyle='-', color='blue', markersize=5)
                plt.title('Account growth over time', fontsize=16)
                plt.xlabel('Time (seconds)', fontsize=12)
                plt.ylabel('Total_score', fontsize=12)
                plt.grid(True, linestyle='--', alpha=0.7)
                plt.tight_layout()
                graphic_path = str(self.GAME_GRAPHICS_DIR / self.PATH_MODE / self.PATH_TO_SAVE_POP_GRAPHIC)
                print(graphic_path)
                plt.savefig(graphic_path)
                plt.close()
            
                self.logger.info(f'The progress chart for total_score has been saved: {graphic_path}')
            
            if graphic_type == self.NAME_LEVEL_GRAPHIC:
                if len(self.data_graphic_pop) < 2:
                    self.logger.warning("Not enough data for the graph")
                    return
            
                timestamps = []
                levels = []
                for data in self.data_graphic_pop:
                    timestamp = data['timestamp']
                    level = data['level']
                    timestamps.append(timestamp)
                    levels.append(level)
            
                plt.figure(figsize=(10, 6))
                plt.plot(timestamps, levels, marker='o', linestyle='-', color='purple', markersize=5)
                plt.title('Level progression over time')
                plt.xlabel('Time (seconds)')
                plt.ylabel('Level')
                plt.grid(True, linestyle='--', alpha=0.6)
                graphic_path = str(self.GAME_GRAPHICS_DIR / self.PATH_MODE / self.PATH_TO_SAVE_LEVEL_GRAPHIC)
                print(graphic_path)
                plt.savefig(graphic_path)
                plt.close()
            
                self.logger.info(f'The level progress graph has been saved: {graphic_path}')
            
            if graphic_type == self.NAME_COLUMNAR_BALLS_GRAPHIC:
                if len(self.popped_colors) < 2:
                    self.logger.warning("Not enough data for the graph")
                    return
            
                counter_сolors = {
                    'red': 0,
                    'blue': 0,
                    'green': 0,
                    'yellow': 0,
                    'white': 0, 
                    'purple': 0,
                    'cyan': 0,
                    'pink': 0,
                    'black': 0
                }
                for data in self.popped_colors:
                    color = data['ball_color']
                    counter_сolors[color] += 1
            
                colors = list(counter_сolors.keys())
                counts = list(counter_сolors.values())
            
                bar_colors_display = []
                for color in colors:
                    if color == 'white':
                        bar_colors_display.append('#AEACAC')
                    else:
                        bar_colors_display.append(color)
            
                plt.figure(figsize=(10, 6))
                bars = plt.bar(colors, counts, color=bar_colors_display, edgecolor='black', linewidth=1.2)
                for bar, count in zip(bars, counts):
                    plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.1, 
                        str(count), ha='center', va='bottom', fontweight='bold', fontsize=11)
                plt.title('Number of burst balls by color', fontsize=14)
                plt.xlabel('Color of the ball', fontsize=12)
                plt.ylabel('Quantity', fontsize=12)
                plt.grid(axis='y', linestyle='--', alpha=0.7)
                plt.tight_layout()
                graphic_path = str(self.GAME_GRAPHICS_DIR / self.PATH_MODE / self.PATH_TO_SAVE_COLUMNAR_BALLS_GRAPHIC)
                print(graphic_path)
                plt.savefig(graphic_path)
                plt.close()
            
                self.logger.info(f'I create a graph with statistics of the number of balls caught by color: {graphic_path}')
            
            if graphic_type == self.NAME_COLUMNAR_COLOR_SCORES_GRAPHIC:
                if len(self.popped_colors) < 2:
                    self.logger.warning("Not enough data for the graph")
                    return
                
                counter_scores_ball = {
                    'red': 0,
                    'blue': 0,
                    'green': 0,
                    'yellow': 0,
                    'white': 0,
                    'purple': 0,
                    'pink': 0,
                    'cyan': 0,    
                    'black': 0,   
                }
                for data in self.popped_colors:
                    color = data['ball_color']
                    score = data['points_per_ball']
                    if color == 'pink' or color == 'cyan' or color == 'black':
                        counter_scores_ball[color] += 0
                    else:
                        counter_scores_ball[color] += score
                
                colors = list(counter_scores_ball.keys())
                scores = list(counter_scores_ball.values())
            
                bar_colors_display = []
                for color in colors:
                    if color == 'white':
                        bar_colors_display.append('#AEACAC')
                    else:
                        bar_colors_display.append(color)
                    
                plt.figure(figsize=(10, 6))
                bars = plt.bar(colors, scores, color=bar_colors_display, edgecolor='black', linewidth=1.2)
                for bar, score in zip(bars, scores):
                    plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.1, 
                        str(score), ha='center', va='bottom', fontweight='bold', fontsize=11)
                plt.title('Number of burst balls by color', fontsize=14)
                plt.xlabel('Color of the ball', fontsize=12)
                plt.ylabel('Quantity', fontsize=12)
                plt.grid(axis='y', linestyle='--', alpha=0.7)
                plt.tight_layout()
                graphic_path = str(self.GAME_GRAPHICS_DIR / self.PATH_MODE / self.PATH_TO_SAVE_COLUNMAR_COLOR_SCORES_GRAPHIC)
                print(graphic_path)
                plt.savefig(graphic_path)
                plt.close()
            
                self.logger.info(f'I create a graph with statistics showing how many points each type of ball scored: {graphic_path}')
            
            if graphic_type == self.NAME_POP_INTERVALS:
                if len(self.popped_colors) < 2:
                    self.logger.warning("Not enough data for the graph")
                    return

                timestamps = []
                for data in self.popped_colors:
                    timestamps.append(data['timestamp'])

                timestamps = sorted(timestamps)
                intervals = np.diff(timestamps)

                plt.figure(figsize=(10, 6))
                plt.hist(intervals, bins=range(0, int(max(intervals)) + 2), 
                    color='skyblue', edgecolor='black', alpha=0.7)
                plt.title('Intervals between bursts of balls', fontsize=14)
                plt.xlabel('Interval (seconds)', fontsize=12)
                plt.ylabel('Number of cases', fontsize=12)
                plt.grid(axis='y', linestyle='--', alpha=0.7)
                plt.xticks(range(0, int(max(intervals)) + 2))
                plt.tight_layout()
                graphic_path = str(self.GAME_GRAPHICS_DIR / self.PATH_MODE / self.PATH_TO_SAVE_POP_INTERVALS)
                print(graphic_path)
                plt.savefig(graphic_path)
                plt.close()
            
                self.logger.info(f"The interval schedule is saved: {graphic_path}")
            
            if graphic_type == self.NAME_POP_HEATMAP:
                if len(self.popped_colors) < 2:
                    self.logger.warning("Not enough data for heatmap")
                    return

                x_coords = [d['ball_x'] for d in self.popped_colors]
                y_coords = [d['ball_y'] for d in self.popped_colors]

                plt.figure(figsize=(10, 6))
                plt.hist2d(
                    x_coords, 
                    y_coords, 
                    bins=(50, 30),
                    range=[[0, self.FRAME_WIDTH], [0, self.FRAME_HEIGHT]],
                    cmap='hot' 
                )
                plt.colorbar(label='Number of pops')
                plt.title('Heatmap of balloon pops', fontsize=14)
                plt.xlabel('X position (pixels)')
                plt.ylabel('Y position (pixels)')
                plt.gca().invert_yaxis()
                plt.tight_layout()
                graphic_path = str(self.GAME_GRAPHICS_DIR / self.PATH_MODE / self.PATH_TO_SAVE_HEATMAP)
                print(graphic_path)
                plt.savefig(graphic_path)
                plt.close()
            
                self.logger.info(f"Heatmap saved: {graphic_path}")
        except Exception as e:
            self.logger.warning(f'An unexpected error has occurred: {e}')
            return None
        
    def cleanup_programm(self) -> None:
        try:
            self.WRITER.release()
            self.logger.warning('Closing the VideoWriter')
            self.CAP.release()
            self.logger.warning('Closing the CAP')
            cv2.destroyAllWindows()
            if not self.pygame_is_not_init:
                pygame.mixer.quit()
                self.logger.warning('Closing the Pygame Mixer')
            return None
        except Exception as e:
            self.logger.error(f"Error during cleanup: {e}")
            raise RuntimeError()
        
    def create_stats_game(self, game_time: int) -> None:
        """Сохраняем всю статистику игры в файлы"""
        self.save_engine()
        self.save_seed()
        self.load_json_data(game_time)
        self.create_json_with_game_constants()
        if self.GAME_MODE == 'singleplayer':
            self.is_new_record_singleplayer_mode(game_time)
            self.create_graphics()
            self.create_graphics(self.NAME_LEVEL_GRAPHIC)
            self.create_graphics(self.NAME_COLUMNAR_BALLS_GRAPHIC)
            self.create_graphics(self.NAME_COLUMNAR_COLOR_SCORES_GRAPHIC)
            self.create_graphics(self.NAME_POP_INTERVALS)
            self.create_graphics(self.NAME_POP_HEATMAP)
        if self.GAME_MODE == 'multiplayer':
            self.is_new_record_multiplayer_mode(game_time)
            self.create_graphics()
            self.create_graphics(self.NAME_LEVEL_GRAPHIC)
            self.create_graphics(self.NAME_COLUMNAR_BALLS_GRAPHIC)
            self.create_graphics(self.NAME_COLUMNAR_COLOR_SCORES_GRAPHIC)
            self.create_graphics(self.NAME_POP_INTERVALS)
            self.create_graphics(self.NAME_POP_HEATMAP)
        if self.GAME_MODE == 'time_mode':
            self.is_new_record_time_mode(game_time)
            self.create_graphics()
            self.create_graphics(self.NAME_LEVEL_GRAPHIC)
            self.create_graphics(self.NAME_COLUMNAR_BALLS_GRAPHIC)
            self.create_graphics(self.NAME_COLUMNAR_COLOR_SCORES_GRAPHIC)
            self.create_graphics(self.NAME_POP_INTERVALS)
            self.create_graphics(self.NAME_POP_HEATMAP)
        self.logger.warning('I close the camera and end the game.')
                            
    def run(self) -> None:
        """Главный цикл игры"""
        try:
            while self.CAP.isOpened():
                ret, frame = self.CAP.read()
                if not ret:
                    self.logger.error('No image was captured. Error. Closing the camera')
                    break
                
                if self.WRITER is None and self.IS_RECORD_VIDEO:
                    h, w = frame.shape[:2]
                    self.fps = self.CAP.get(cv2.CAP_PROP_FPS) or 20.0
                    self.WRITER = cv2.VideoWriter(
                        str(self.GAME_DATA_DIR / self.PATH_MODE / self.PATH_TO_OUTPUT_VIDEO),
                        self.FOURCC,
                        self.fps,
                        (w, h),
                        isColor=True
                    )
                frame = cv2.flip(frame, 1)
                game_time = self.get_time()

                if self.IS_TIME_FOR_END_GAME_MODE:
                    if round(game_time) >= self.TIME_FOR_END_GAME:
                        self.create_stats_game(round(game_time))
                        self.logger.warning(f"""Game time is over. Turning off the camera. Your final statistics:
                        Total score: {self.total_score},
                        Score: {self.score},
                        Level: {self.level}
                        """)
                        break
                    else:
                        pass
                
                if self.drawing_canvas is None:
                    h, w = frame.shape[:2]
                    self.drawing_canvas = np.zeros((h, w, 3), dtype=np.uint8)
            
                data_face = self.detect_face(frame)
                if self.IS_MULTIPLAYER:
                    data_face = [face for face in self.players_faces]
                if data_face is None:
                    if self.ball_position:
                        cv2.circle(frame, self.ball_position, self.BALL_RADIUS, self.ball_color, self.THICKNESS_BALL)
                    cv2.putText(frame, f'Total Score: {round(self.total_score, 1)}', self.TOTAL_SCORE_POSITION, cv2.FONT_HERSHEY_SIMPLEX, self.TEXT_SIZE, (0, 255, 0), self.THICKNESS_TEXT, cv2.LINE_AA)
                    cv2.putText(frame, f'Time: {round(game_time)} sec', self.TIME_POSITION, cv2.FONT_HERSHEY_SIMPLEX, self.TEXT_SIZE, (0, 255, 0), self.THICKNESS_TEXT, cv2.LINE_AA)
                    cv2.putText(frame, f'Level: {self.level} ({round(self.score - self.POINTS_PER_LEVEL, 1)})', self.SCORE_LEVEL_POSITION, cv2.FONT_HERSHEY_SIMPLEX, self.TEXT_SIZE, (0, 255, 0), self.THICKNESS_TEXT, cv2.LINE_AA)
                    cv2.putText(frame, f'BOOST: {self.point_multiplier}X', self.BOOSTER_POSITION, cv2.FONT_HERSHEY_SIMPLEX, self.TEXT_SIZE, (0, 255, 0), self.THICKNESS_TEXT, cv2.LINE_AA)
                    cv2.putText(frame, f'COMBO: {self.combo_counter}X', self.COMBO_TEXT_POSITION, cv2.FONT_HERSHEY_SIMPLEX, self.TEXT_SIZE, (0, 255, 0), self.THICKNESS_TEXT, cv2.LINE_AA)
                    
                    #if time.time() - self.point_multiplier_time >= self.MULTIPLIER_TIME_FOR_END:
                    #    self.point_multiplier = 1
                    #    self.multipliers_is_run = False
                    
                    output_frame = cv2.addWeighted(frame, 0.9, self.drawing_canvas, 1.0, 0)
                    if self.IS_RECORD_VIDEO and self.WRITER is not None:
                        self.WRITER.write(output_frame)
                    cv2.imshow('BALL GAME', output_frame) 
                    
                    key = cv2.waitKey(1) & 0xFF
                    if key == 27 or cv2.getWindowProperty("BALL GAME", cv2.WND_PROP_VISIBLE) < 1 or self.DEAD:
                        if self.DEAD:
                            self.play_sound('bomb_boom')
                            self.logger.info("You've been blown up by a balloon bomb. Your stats are saved. Game over")
                        break 
                    continue
                
                if not self.IS_MULTIPLAYER:
                    x, y, width, height = data_face
                    
                    #x_logical = self.FRAME_WIDTH - (x + width)
                    #width_logical = width  # ширина не меняется
                    #logical_bbox = (x_logical, y, width_logical, height)
                    #self.get_ball(logical_bbox, frame.shape)
                    #self.is_touch_ball(logical_bbox, game_time=game_time)
                    
                    self.get_ball((x, y, width, height), frame.shape)
                    self.is_touch_ball((x, y, width, height), game_time=game_time)
                    cv2.rectangle(frame, (x, y), (x + width, y + height), (0, 255, 0), self.THICKNESS_LINE)
                else:
                    self.get_ball_in_multiplayer(frame.shape)
                    
                    for face in self.players_faces:
                        self.is_touch_ball((face['x'], face['y'], face['width'], face['height']), game_time=game_time)
                        cv2.rectangle(frame, (face['x'], face['y']), (face['x'] + face['width'], face['y'] + face['height']), (0, 255, 0), self.THICKNESS_LINE)

                cv2.putText(frame, f'Total Score: {round(self.total_score, 1)}', self.TOTAL_SCORE_POSITION, cv2.FONT_HERSHEY_SIMPLEX, self.TEXT_SIZE, (0, 255, 0), self.THICKNESS_TEXT, cv2.LINE_AA)
                cv2.putText(frame, f'Time: {round(game_time)} sec', self.TIME_POSITION, cv2.FONT_HERSHEY_SIMPLEX, self.TEXT_SIZE, (0, 255, 0), self.THICKNESS_TEXT, cv2.LINE_AA)
                cv2.putText(frame, f'Level: {self.level} ({round(self.score - self.POINTS_PER_LEVEL, 1)})', self.SCORE_LEVEL_POSITION, cv2.FONT_HERSHEY_SIMPLEX, self.TEXT_SIZE, (0, 255, 0), self.THICKNESS_TEXT, cv2.LINE_AA)
                cv2.putText(frame, f'BOOST: {self.point_multiplier}X', self.BOOSTER_POSITION, cv2.FONT_HERSHEY_SIMPLEX, self.TEXT_SIZE, (0, 255, 0), self.THICKNESS_TEXT, cv2.LINE_AA)
                cv2.putText(frame, f'COMBO: {self.combo_counter}X', self.COMBO_TEXT_POSITION, cv2.FONT_HERSHEY_SIMPLEX, self.TEXT_SIZE, (0, 255, 0), self.THICKNESS_TEXT, cv2.LINE_AA)
                
                if self.ball_position:
                    cv2.circle(frame, self.ball_position, self.BALL_RADIUS, self.ball_color, self.THICKNESS_BALL)
                    
                #if self.ball_position:
                    #cv2.circle(frame, self.ball_position, self.BALL_RADIUS, self.ball_color, self.THICKNESS_BALL)

                    #x_mirror, y_mirror = self.ball_position
                    #x_real_in_mirror_coords = self.FRAME_WIDTH - x_mirror  
                    #cv2.circle(frame, (x_real_in_mirror_coords, y_mirror), self.BALL_RADIUS, (255, 51, 51), 2)  
                
                output_frame = cv2.addWeighted(frame, 0.9, self.drawing_canvas, 1.0, 0)
                if self.IS_RECORD_VIDEO and self.WRITER is not None:
                    self.WRITER.write(output_frame)
                cv2.imshow('BALL GAME', output_frame)  
                
                key = cv2.waitKey(1) & 0xFF
                if key == 27 or cv2.getWindowProperty("BALL GAME", cv2.WND_PROP_VISIBLE) < 1 or self.DEAD:
                    if self.DEAD:
                        self.play_sound('bomb_boom')
                        self.logger.info("You've been blown up by a balloon bomb. Your stats are saved. Game over")
                    break
        except KeyboardInterrupt:
            self.logger.warning('The user terminated the program using the keyboard combination (Ctrl + C)')
            self.create_stats_game(round(game_time))
        except Exception as e:
            self.logger.critical(f"Unexpected error in main loop: {e}", exc_info=True)
            self.create_stats_game(round(game_time))
            raise RuntimeError(f'A critical error has occurred: {e}')
        finally:
            self.create_stats_game(round(game_time))
            self.cleanup_programm()
                
if __name__ == '__main__':
    face = BallHeadGame(IS_RECORD_VIDEO=True)
    face.run()
    
    # сделать фантомный шарик 
    # сделать шарик ускорения и замедления (будет менять cooldown только для Time mode)
    # сделать шарик-шокер (будет трятси экран)
    # сделать шарик-шипастик (будет последующие очки от 5-10 шариков будет отнимать)
    # добавить новые графики и статистику связанную с комбо-системой