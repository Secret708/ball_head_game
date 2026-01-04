from config.config import GameParams, SystemGameCustomization, CustomizationGame
from utils.utils import CreateGameLogger
from utils.game_utils import MathGameUtils
from utils.engine_utils import EngineUtils
from managers.music_manager import MusicManager

import numpy as np
import time
    
class GameUpdater():
    """
        Class for updating the game (level and balls)
    """
    def __init__(self):
        """
            We initialize the necessary parameters and create class objects
        """
        self.params_parser = GameParams()
        self.system_params = SystemGameCustomization()
        self.customization_parser = CustomizationGame()
        self.math_utils = MathGameUtils()
        self.music_manager = MusicManager()
        self.logger = CreateGameLogger()
        
        self.score = self.params_parser.score
        self.level = self.params_parser.level
        self.POINTS_PER_LEVEL = self.system_params.POINTS_PER_LEVEL
        self.LEVEL_UP_INCREMENT = self.system_params.LEVEL_UP_INCREMENT
        self.game_time = self.params_parser.game_time
        self.balls_popped = self.params_parser.balls_popped
        self.total_score = self.params_parser.total_score
        self.WEIGHTS = self.customization_parser.WEIGHTS
        self.WEIGHTS_INCREMENT = self.system_params.WEIGHTS_INCREMENT
        self.BALL_RADIUS = self.customization_parser.BALL_RADIUS
        self.BALL_SPAWN_COOLDOWN = self.system_params.BALL_SPAWN_COOLDOWN
        self.new_cooldown = self.params_parser.new_cooldown
        self.ball_position = self.params_parser.ball_position
        
        self.level_stats = self.params_parser.level_stats
        
    def update_level(self) -> bool:
        """Checks for level update

        Returns:
            bool: Returns True if the level and constants are updated, otherwise returns False
        """
        if self.score >= self.POINTS_PER_LEVEL:
            while self.score >= self.POINTS_PER_LEVEL:
                self.logger.record_log(message='I update the level and reset self.score', log_type='info')
                self.level_stats[f'Level_{self.level}'] = {
                    'time': self.game_time,
                    'balls_popped': self.balls_popped,
                    'total_score': self.total_score
                }
                self.level += 1
                self.score -= self.POINTS_PER_LEVEL
                self.POINTS_PER_LEVEL += self.LEVEL_UP_INCREMENT
                self.logger.record_log(message=f'The number of shackles required to advance to the next level has increased: {self.POINTS_PER_LEVEL}', log_type='info')
                if self.level > 2:
                    for i in range(len(self.WEIGHTS)):
                        if i == 6:
                            self.WEIGHTS[i] = min(0.5, self.WEIGHTS[i] + self.WEIGHTS_INCREMENT)
                        else:
                            self.WEIGHTS[i] = self.math_utils.get_new_weight(self.WEIGHTS[i])
                        
                        total = sum(self.WEIGHTS)
                    if total <= 0:
                        self.logger.record_log(message="All weights became zero! Resetting to uniform.", log_type='warning')
                        self.WEIGHTS = [1.0 / len(self.WEIGHTS)] * len(self.WEIGHTS)
                    else:
                        self.WEIGHTS = [w / total for w in self.WEIGHTS]

                    self.logger.record_log(message=f'New normalized weights: {self.WEIGHTS}', log_type='info')
                    self.BALL_RADIUS = self.math_utils.new_ball_radius()
                    self.logger.record_log(message=f'New ball radius: {self.BALL_RADIUS}', log_type='info')
                    self.new_cooldown = float(self.BALL_SPAWN_COOLDOWN) - (self.level / 10) + 0.2
                    self.new_cooldown = max(0.2, self.new_cooldown)
                    if self.new_cooldown >= 0.2:
                        self.logger.record_log(message=f'Level up! New new_cooldown: {self.new_cooldown}', log_type='info')
                self._update_level_params()
            else:
                return True
        else:
            return False
                
    def _update_level_params(self) -> None:
        """Updates all game parameters, adding updated versions to the data class

        Returns:
            None: updates the parameters of a dataclass
        """
        self.params_parser.level = self.level
        self.params_parser.score = self.score
        self.system_params.POINTS_PER_LEVEL = self.POINTS_PER_LEVEL 
        self.customization_parser.WEIGHTS = self.WEIGHTS
        self.customization_parser.BALL_RADIUS = self.BALL_RADIUS
        self.params_parser.new_cooldown = self.new_cooldown
        self.params_parser.level_stats = self.level_stats
        self.logger.record_log(message='Game parameters have been changed during a level update', log_type='info')
        
        return None
        
    def is_touch_ball(self) -> bool:
        """Checks for collision between the ball and the player

        Returns:
            bool: returns True if there was a touch and False if there was not
        """
        if self.ball_position is None:
            return False

        x_ball, y_ball = self.ball_position
        x_face, y_face, w_face, h_face = self.params_parser.bbox

        closest_x = np.clip(x_ball, x_face, x_face + w_face)
        closest_y = np.clip(y_ball, y_face, y_face + h_face)

        distance = np.sqrt((x_ball - closest_x)**2 + (y_ball - closest_y)**2)

        if distance <= self.BALL_RADIUS:
            ball_score = self.params_parser.COLOR_TO_SCORE[self.params_parser.ball_color]
            if ball_score == 'dead' and self.level >= 4:
                self.params_parser.DEAD = True
                self.params_parser.IS_BALL_IN_FRAME = False
                return True
            
            if ball_score == '2X' and self.level >= 2:
                self.params_parser.point_multiplier = 2
                self.params_parser.point_multiplier_time = time.time()
                self.params_parser.multipliers_is_run = True
                
            if ball_score == '3X' and self.level >= 2:
                self.params_parser.point_multiplier = 3
                self.params_parser.point_multiplier_time = time.time()
                self.params_parser.multipliers_is_run = True
                
            self.balls_popped += 1
            self.params_parser.IS_BALL_IN_FRAME = False
            self.logger.record_log(message=f'Popping the balloon. Score: +{ball_score}', log_type='info')
            self._write_stats(ball_score, self.params_parser.game_time)
            self.math_utils.get_combo()
            if isinstance(ball_score, str):
                numeric_score = 0
            else:
                numeric_score = ball_score
            points = (numeric_score + self.params_parser.combo / 10) * self.params_parser.point_multiplier
            score = self.score + np.ceil(points * 10) / 10
            total_score =  self.total_score + np.ceil(points * 10) / 10
            self.params_parser.score = score
            self.params_parser.total_score = total_score
            if self.update_level():
                self.music_manager.play_level_music()
            else:
                self.music_manager.play_ball_music()
            self.params_parser.ball_position = None
            self.logger.record_log(message='I am entering data for plotting', log_type='info')
            return True
        return False
    
    def _write_stats(self, ball_score: int, game_time: int=1) -> None:
        """Helper function for writing statistics to a file

        Args:
            ball_score (int): number of points per ball
            game_time (int, optional): time spent in the game. Defaults to 1.

        Returns:
            None: writes certain data into lists and dictionaries
        """
        self.params_parser.data_graphic_pop.append({
            'timestamp': round(game_time),
            'total_score': self.total_score,
            'level': self.level
        })
        self.params_parser.popped_colors.append({
            'ball_color': self.params_parser.COLOR_TO_NAME_COLOR[self.params_parser.ball_color],
            'points_per_ball': ball_score,
            'timestamp': round(game_time),
            'ball_x': self.params_parser.ball_position[0],
            'ball_y': self.params_parser.ball_position[1],
            'combo': self.params_parser.combo
        })
        return None
        
class GameBallMaker():
    """
        Class for generating balls in singleplayer and multiplayer modes
    """
    def __init__(self):
        """
            Creates class objects and initializes the NumPy engine
        """
        self.engine_utils = EngineUtils()
        self.customization_parser = CustomizationGame()
        self.system_parser = SystemGameCustomization()
        self.params_parser = GameParams()
        self.logger = CreateGameLogger()
        
        self.engine = self.engine_utils.engine
    
    def get_ball(self, bbox_face: tuple[int, int, int, int], frame_shape: tuple[int, int, int]) -> None:
        """We get the position and color for the new ball

        Args:
            bbox_face (tuple[int, int, int, int]): face position from mediapipe (face rectangle)
            frame_shape (tuple[int, int, int]): frame coordinates

        Returns:
            None: updates the required data in the dataclass
        """
        current_time = time.time()
        if self.params_parser.level > 3:
            self.params_parser.IS_BALL_IN_FRAME = False
        
        if not self.params_parser.IS_BALL_IN_FRAME and current_time - self.params_parser.spawn_time > self.params_parser.new_cooldown:
            self.logger.record_log(message='Generating the position of the new ball', log_type='info')
            frame_height, frame_width = frame_shape[:2]
            
            x_face, y_face, width_face, height_face = bbox_face
            
            for _ in range(self.system_parser.GENERATION_ATTEMPS):  
                ball_x = self.engine.integers(self.customization_parser.BALL_RADIUS, frame_width - self.customization_parser.BALL_RADIUS)
                ball_y = self.engine.integers(self.customization_parser.BALL_RADIUS, frame_height - self.customization_parser.BALL_RADIUS)

                closest_x = np.clip(ball_x, x_face, x_face + width_face)
                closest_y = np.clip(ball_y, y_face, y_face + height_face)
                distance = np.sqrt((ball_x - closest_x)**2 + (ball_y - closest_y)**2)

                if distance > self.customization_parser.BALL_RADIUS + 10:
                    self.params_parser.ball_position = (ball_x, ball_y)
                    self._get_valuable_ball_color()                                                
                    self.params_parser.spawn_time = current_time
                    self.params_parser.IS_BALL_IN_FRAME = True
        
        return None
    
    def get_ball_in_multiplayer(self, frame_shape: tuple[int, int, int]) -> bool:
        """Gets ball data in multiplayer mode

        Args:
            frame_shape (tuple[int, int, int]): frame coordinates

        Returns:
            bool: returns True if the ball was found and False if it was not found.
        """
        if self.params_parser.level > 3:
            self.params_parser.IS_BALL_IN_FRAME = False
        
        if self.params_parser.IS_BALL_IN_FRAME:
            return False

        current_time = time.time()
        if current_time - self.params_parser.spawn_time <= self.params_parser.new_cooldown:
            return False

        faces = self.params_parser.multiplayer_faces
        if not faces:
            return False

        for attempt in range(self.system_parser.GENERATION_ATTEMPS):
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
                        if dist <= self.customization_parser.BALL_RADIUS:
                            safe = False
                            break
                    if safe:
                        self.params_parser.ball_position = (bx, by)
                        self._get_valuable_ball_color()
                        self.params_parser.spawn_time = current_time
                        self.params_parser.IS_BALL_IN_FRAME = True
                        self.logger.record_log(message=f"Safe ball found at {bx}, {by} on attempt {attempt}", log_type='info')
                        return True

        self.logger.record_log(message="Failed to generate any safe ball after all attempts", log_type='warning')
        return False
    
    def _generate_ball_candidate(self, avoid_face: dict, frame_shape: tuple[int, int, int]) -> tuple[int, int] | None:
        """A helper function that generates a single ball position based on the players' face positions

        Args:
            avoid_face (dict): face position from mediapipe
            frame_shape (tuple[int, int, int]): frame coordinates

        Returns:
            tuple[int, int] | None: We return the candidate's position or None if we couldn't find it
        """
        h, w = frame_shape[:2]
        x_f, y_f = avoid_face['x'], avoid_face['y']
        w_f, h_f = avoid_face['width'], avoid_face['height']

        for _ in range(self.system_parser.GENERATION_ATTEMPS):
            bx = self.engine.integers(self.customization_parser.BALL_RADIUS, w - self.customization_parser.BALL_RADIUS)
            by = self.engine.integers(self.customization_parser.BALL_RADIUS, h - self.customization_parser.BALL_RADIUS)

            closest_x = np.clip(bx, x_f, x_f + w_f)
            closest_y = np.clip(by, y_f, y_f + h_f)
            dist = np.hypot(bx - closest_x, by - closest_y)

            if dist > self.customization_parser.BALL_RADIUS + 10:
                return (bx, by)
        return None
    
    def _get_valuable_ball_color(self) -> None:
        """Helper function to get the correct color of the ball

        Raises:
            RuntimeError: unknown error

        Returns:
            None: writes down the correct color of the ball
        """
        try:
            ball_color = tuple(self.engine.choice(self.params_parser.BALL_COLORS, p=self.customization_parser.WEIGHTS).tolist())
            ball_name_color = self.params_parser.COLOR_TO_NAME_COLOR[ball_color]
            if self.params_parser.level < 2:
                while ball_name_color in ('black', 'cyan', 'pink'):
                    ball_color = tuple(self.engine.choice(self.params_parser.BALL_COLORS, p=self.customization_parser.WEIGHTS).tolist())
                    ball_name_color = self.params_parser.COLOR_TO_NAME_COLOR[ball_color]
            if self.params_parser.level < 4:
                while ball_name_color == 'black':
                    ball_color = tuple(self.engine.choice(self.params_parser.BALL_COLORS, p=self.customization_parser.WEIGHTS).tolist())
                    ball_name_color = self.params_parser.COLOR_TO_NAME_COLOR[ball_color]
            if self.params_parser.multipliers_is_run and (ball_color == 'cyan' or ball_color == 'pink') and self.params_parser.level >= 2:
                while ball_name_color == 'cyan' or ball_color == 'pink':
                    ball_color = tuple(self.engine.choice(self.params_parser.BALL_COLORS, p=self.customization_parser.WEIGHTS).tolist())
                    ball_name_color = self.params_parser.COLOR_TO_NAME_COLOR[ball_color]       
            self.params_parser.ball_color = ball_color
            return None
        except Exception as e:
            self.logger.record_log(message=f'An unknown error occurred: {e}', log_type='error')
            raise RuntimeError(f'An unknown error occurred: {e}')                  