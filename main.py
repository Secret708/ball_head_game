from core.main_manager import GameBallMaker, GameUpdater
from core.mediapipe_manager import MediapipeManager

from managers.validate_manager import GameParamsValidator
from managers.music_manager import MusicManager
from managers.json_manager import JsonLoader
from managers.constant_manager import ConstantsLoader

from utils.utils import CreateGameLogger, CameraUtils
from utils.paths_utils import PathsCreator, PathsModer
from utils.engine_utils import SeedUtils, EngineUtils
from utils.game_utils import MathGameUtils, MainGameUtils

from config.config import config

import cv2
import numpy as np
import time

class BallHeadGame():
    """
        The main game class with the main cycle
    """
    def __init__(self):
        """
            Initializes all classes for the game to work correctly
        """        
        self.config = config
                
        self.paths_moder = PathsModer(self.config)
        self.paths_moder.get_path_mode(mode=self.config.system.GAME_MODE)
    
        self.logger = CreateGameLogger(self.config)
        
        self.paths_creator = PathsCreator(self.config, self.logger)
        self.paths_creator.create_init_paths()
        
        if self.config.preloading.IS_LOAD_CONSTANTS:
            self.constant_loader = ConstantsLoader(self.config, self.logger)
            self.constant_loader.load_constants()
            self.paths_moder.get_path_mode(mode=self.config.system.GAME_MODE)
        if self.config.preloading.IS_LOAD_DATA_FOR_GAME:
            self.json_loader = JsonLoader(self.config, self.logger)
            self.json_loader.load_json_data()
        if self.config.preloading.IS_LOAD_SEED:
            self.seed_utils = SeedUtils(self.config, self.logger)
            self.seed_utils.load_seed()
        self.engine_utils = EngineUtils(self.config, self.logger)
        if self.config.preloading.IS_LOAD_NUMPY_ENGINE:
            self.engine_utils.load_engine()
        else:
            self.engine_utils.create_engine()          
        
        self.all_params_validator = GameParamsValidator(self.config, self.logger)
        self.all_params_validator.validation()
            
        self.music_manager = MusicManager(self.config, self.logger)
        self.music_manager.pygame_mixer_init()
        
        self.camera_utils = CameraUtils(self.config, self.logger)
        self.camera_utils.get_camera()
        
        if not self.config.preloading.IS_LOAD_DATA_FOR_GAME:
            self.config.game_params.start_time = time.time()
        
        self.game_math_utils = MathGameUtils(self.config)
        self.main_game_utils = MainGameUtils(self.config, self.logger)
        
        self.mediapipe_manager = MediapipeManager(self.config, self.logger)
        self.ball_maker = GameBallMaker(self.config, self.logger)
        self.game_updater = GameUpdater(self.config, self.logger)
        
        if self.config.system.GAME_MODE == 'multiplayer':
            self.config.game_params.IS_MULTIPLAYER = True
        
        if self.config.system.GAME_MODE == 'time_mode':
            self.config.game_params.IS_TIME_FOR_END_GAME_MODE = True   
            
        self.THICKNESS_BALL = -1
        self.COLOR = (0, 255, 0)
        
    def run_game_cycle(self) -> None:
        """Starts the main game loop

        Raises:
            RuntimeError: unknown errors
            
        Return:
            None: 
        """
        try:
            while self.config.game_params.cap.isOpened():
                ret, frame = self.config.game_params.cap.read()
                if not ret:
                    self.logger.record_log(message='No image was captured. Error. Closing the camera', log_type='error')
                    break
            
                self.camera_utils.get_writer(frame)
                frame = cv2.flip(frame, 1)
                self.game_math_utils.get_time()
                
                if self.config.game_params.drawing_canvas is None:
                    h, w = frame.shape[:2]
                    self.config.game_params.drawing_canvas = np.zeros((h, w, 3), dtype=np.uint8)
                
                self.mediapipe_manager.detect_face(frame)
                data_face = self.config.game_params.bbox
                if self.config.game_params.IS_MULTIPLAYER:
                    data_face = [face for face in self.config.game_params.multiplayer_faces]
                if data_face is None:
                    if self.config.game_params.ball_position:
                        cv2.circle(frame, self.config.game_params.ball_position, self.config.customization.BALL_RADIUS, self.config.game_params.ball_color, self.THICKNESS_BALL)
                    cv2.putText(frame, f'Total Score: {round(self.config.game_params.total_score, 1)}', self.config.customization.TOTAL_SCORE_POSITION, cv2.FONT_HERSHEY_SIMPLEX, self.config.customization.TEXT_SIZE, self.COLOR, self.config.customization.THICKNESS_TEXT, cv2.LINE_AA)
                    cv2.putText(frame, f'Time: {round(self.config.game_params.game_time)} sec', self.config.customization.TIME_POSITION, cv2.FONT_HERSHEY_SIMPLEX, self.config.customization.TEXT_SIZE, self.COLOR, self.config.customization.THICKNESS_TEXT, cv2.LINE_AA)
                    cv2.putText(frame, f'Level: {self.config.game_params.level} ({round(self.config.game_params.score - self.config.system.POINTS_PER_LEVEL, 1)})', self.config.customization.SCORE_LEVEL_POSITION, cv2.FONT_HERSHEY_SIMPLEX, self.config.customization.TEXT_SIZE, self.COLOR, self.config.customization.THICKNESS_TEXT, cv2.LINE_AA)
                    cv2.putText(frame, f'BOOST: {self.config.game_params.point_multiplier}X', self.config.customization.BOOSTER_POSITION, cv2.FONT_HERSHEY_SIMPLEX, self.config.customization.TEXT_SIZE, self.COLOR, self.config.customization.THICKNESS_TEXT, cv2.LINE_AA)
                    cv2.putText(frame, f'COMBO: {self.config.game_params.combo}X', self.config.customization.COMBO_TEXT_POSITION, cv2.FONT_HERSHEY_SIMPLEX, self.config.customization.TEXT_SIZE, self.COLOR, self.config.customization.THICKNESS_TEXT, cv2.LINE_AA)
                
                    self.game_updater.update_multiplier()
                    
                    if self.config.game_params.IS_TIME_FOR_END_GAME_MODE:
                        if round(self.config.game_params.game_time) >= self.config.system.TIME_FOR_END_GAME:
                            self.logger.record_log(message=f"""Game time is over. Turning off the camera. Your final statistics:
                                Total score: {self.config.game_params.total_score},
                                Score: {self.config.game_params.score},
                                Level: {self.config.game_params.level}
                                """, log_type='warning')
                            break
            
                    output_frame = cv2.addWeighted(frame, 0.9, self.config.game_params.drawing_canvas, 1.0, 0)
                    if self.config.preloading.IS_RECORD_VIDEO and self.config.game_params.writer is not None:
                        self.config.game_params.writer.write(output_frame)
                    cv2.imshow(self.config.customization.MONITOR_NAME, output_frame)
            
                    key = cv2.waitKey(1) & 0xFF
                    if key == 27 or cv2.getWindowProperty(self.config.customization.MONITOR_NAME, cv2.WND_PROP_VISIBLE) < 1 or self.config.game_params.DEAD:
                        if self.config.game_params.DEAD:
                            self.music_manager.play_dead_bomb()
                            self.logger.record_log(message="You've been blown up by a balloon bomb. Your stats are saved. Game over", log_type='info')
                        break
                    continue
            
                if not self.config.game_params.IS_MULTIPLAYER:
                    x, y, width, height = self.config.game_params.bbox
                
                    self.ball_maker.get_ball(self.config.game_params.bbox, frame.shape)
                    self.game_updater.is_touch_ball()
                    cv2.rectangle(frame, (x, y), (x + width, y + height), self.COLOR, self.config.customization.THICKNESS_LINE)
                else:
                    self.ball_maker.get_ball_in_multiplayer(frame.shape)
                
                    for face in self.config.game_params.multiplayer_faces:
                        self.game_updater.is_touch_ball()
                        cv2.rectangle(frame, (face['x'], face['y']), (face['x'] + face['width'], face['y'] + face['height']), self.COLOR, self.config.customization.THICKNESS_LINE)
            
                cv2.putText(frame, f'Total Score: {round(self.config.game_params.total_score, 1)}', self.config.customization.TOTAL_SCORE_POSITION, cv2.FONT_HERSHEY_SIMPLEX, self.config.customization.TEXT_SIZE, self.COLOR, self.config.customization.THICKNESS_TEXT, cv2.LINE_AA)
                cv2.putText(frame, f'Time: {round(self.config.game_params.game_time)} sec', self.config.customization.TIME_POSITION, cv2.FONT_HERSHEY_SIMPLEX, self.config.customization.TEXT_SIZE, self.COLOR, self.config.customization.THICKNESS_TEXT, cv2.LINE_AA)
                cv2.putText(frame, f'Level: {self.config.game_params.level} ({round(self.config.game_params.score - self.config.system.POINTS_PER_LEVEL, 1)})', self.config.customization.SCORE_LEVEL_POSITION, cv2.FONT_HERSHEY_SIMPLEX, self.config.customization.TEXT_SIZE, self.COLOR, self.config.customization.THICKNESS_TEXT, cv2.LINE_AA)
                cv2.putText(frame, f'BOOST: {self.config.game_params.point_multiplier}X', self.config.customization.BOOSTER_POSITION, cv2.FONT_HERSHEY_SIMPLEX, self.config.customization.TEXT_SIZE, self.COLOR, self.config.customization.THICKNESS_TEXT, cv2.LINE_AA)
                cv2.putText(frame, f'COMBO: {self.config.game_params.combo}X', self.config.customization.COMBO_TEXT_POSITION, cv2.FONT_HERSHEY_SIMPLEX, self.config.customization.TEXT_SIZE, self.COLOR, self.config.customization.THICKNESS_TEXT, cv2.LINE_AA)        
            
                if self.config.game_params.ball_position:
                    cv2.circle(frame, self.config.game_params.ball_position, self.config.customization.BALL_RADIUS, self.config.game_params.ball_color, self.THICKNESS_BALL)
                
                self.game_updater.update_multiplier()
                
                if self.config.game_params.IS_TIME_FOR_END_GAME_MODE:
                    if round(self.config.game_params.game_time) >= self.config.system.TIME_FOR_END_GAME:
                        self.logger.record_log(message=f"""Game time is over. Turning off the camera. Your final statistics:
                            Total score: {self.config.game_params.total_score},
                            Score: {self.config.game_params.score},
                            Level: {self.config.game_params.level}
                            """, log_type='warning')
                        break
                
                output_frame = cv2.addWeighted(frame, 0.9, self.config.game_params.drawing_canvas, 1.0, 0)
                if self.config.preloading.IS_RECORD_VIDEO and self.config.game_params.writer is not None:
                    self.config.game_params.writer.write(output_frame)
                cv2.imshow(self.config.customization.MONITOR_NAME, output_frame)
            
                key = cv2.waitKey(1) & 0xFF
                if key == 27 or cv2.getWindowProperty(self.config.customization.MONITOR_NAME, cv2.WND_PROP_VISIBLE) < 1 or self.config.game_params.DEAD:
                    if self.config.game_params.DEAD:
                        self.music_manager.play_dead_bomb()
                        self.logger.record_log(message="You've been blown up by a balloon bomb. Your stats are saved. Game over", log_type='info')
                    break
                
        except KeyboardInterrupt:
            self.logger.record_log(message='The user terminated the program using the keyboard combination (Ctrl + C)', log_type='warning')
        except Exception as e:
            self.main_game_utils.create_stats_game()
            self.main_game_utils.cleanup_programm()
            self.logger.record_log(message=f"Unexpected error in main loop: {e}", log_type='critical')
            raise RuntimeError(f'A critical error has occurred: {e}')
        finally:
            self.main_game_utils.create_stats_game()
            self.main_game_utils.cleanup_programm()    
            
if __name__ == '__main__':
    game = BallHeadGame()
    game.run_game_cycle()
