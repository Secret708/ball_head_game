from utils.utils import CreateGameLogger
from utils.game_utils import MathGameUtils
from managers.music_manager import MusicManager

import numpy as np
import time
    
class GameUpdater():
    """
        Class for updating the game (level and balls)
    """
    def __init__(self, config, logger):
        """We initialize the necessary parameters and create class objects
        
        Args:
            config (Any): a class that stores objects of other classes for accessing them
            logger (Any): game logger
        """
        self.config = config
        self.logger = logger
        
        self.math_utils = MathGameUtils(self.config)
        self.music_manager = MusicManager(self.config, self.logger)
        
    def update_level(self) -> bool:
        """Checks for level update

        Returns:
            bool: Returns True if the level and constants are updated, otherwise returns False
        """
        if self.config.game_params.score >= self.config.system.POINTS_PER_LEVEL:
            while self.config.game_params.score >= self.config.system.POINTS_PER_LEVEL:
                self.logger.record_log(message='I update the level and reset self.score', log_type='info')
                self.config.game_params.level_stats[f'Level_{self.config.game_params.level}'] = {
                    'time': self.config.game_params.game_time,
                    'balls_popped': self.config.game_params.balls_popped,
                    'total_score': self.config.game_params.total_score
                }
                self.config.game_params.level += 1
                self.config.game_params.score -= self.config.system.POINTS_PER_LEVEL
                self.config.system.POINTS_PER_LEVEL += self.config.system.LEVEL_UP_INCREMENT
                self.logger.record_log(message=f'The number of shackles required to advance to the next level has increased: {self.config.system.POINTS_PER_LEVEL}', log_type='info')
                if self.config.game_params.level > 2:
                    for i in range(len(self.config.customization.WEIGHTS)):
                        if i == 6:
                            self.config.customization.WEIGHTS[i] = min(0.5, self.config.customization.WEIGHTS[i] + self.config.system.WEIGHTS_INCREMENT)
                        else:
                            self.config.customization.WEIGHTS[i] = self.math_utils.get_new_weight(self.config.customization.WEIGHTS[i])
                        
                        total = sum(self.config.customization.WEIGHTS)
                    if total <= 0:
                        self.logger.record_log(message="All weights became zero! Resetting to uniform.", log_type='warning')
                        self.config.customization.WEIGHTS = [1.0 / len(self.config.customization.WEIGHTS)] * len(self.config.customization.WEIGHTS)
                    else:
                        self.config.customization.WEIGHTS = [w / total for w in self.config.customization.WEIGHTS]

                    self.logger.record_log(message=f'New normalized weights: {self.config.customization.WEIGHTS}', log_type='info')
                    self.config.customization.BALL_RADIUS = self.math_utils.new_ball_radius()
                    self.logger.record_log(message=f'New ball radius: {self.config.customization.BALL_RADIUS}', log_type='info')
                    self.config.game_params.new_cooldown = float(self.config.system.BALL_SPAWN_COOLDOWN) - (self.config.game_params.level / 10) + 0.2
                    self.config.game_params.new_cooldown = max(0.2, self.config.game_params.new_cooldown)
                    if self.config.game_params.new_cooldown >= 0.2:
                        self.logger.record_log(message=f'Level up! New new_cooldown: {self.config.game_params.new_cooldown}', log_type='info')
            else:
                return True
        else:
            return False
        
    def update_multiplier(self) -> None:
        """Function to refresh the multiplier (reset its effect after the timer expires)

        Returns:
            None: cancels the multiplier completely if it was working
        """
        if self.config.game_params.multipliers_is_run and (time.time() - self.config.game_params.point_multiplier_time >= self.config.system.MULTIPLIER_TIME_FOR_END):
            self.config.game_params.point_multiplier_time = 0
            self.config.game_params.point_multiplier = 1
            self.config.game_params.multipliers_is_run = False
            self.logger.record_log(message='The multiplier has expired. The multiplier has been reset', log_type='info')
        return None
        
    def is_touch_ball(self) -> bool:
        """Checks for collision between the ball and the player

        Returns:
            bool: returns True if there was a touch and False if there was not
        """
        if self.config.game_params.ball_position is None:
            return False

        x_ball, y_ball = self.config.game_params.ball_position
        x_face, y_face, w_face, h_face = self.config.game_params.bbox

        closest_x = np.clip(x_ball, x_face, x_face + w_face)
        closest_y = np.clip(y_ball, y_face, y_face + h_face)

        distance = np.sqrt((x_ball - closest_x)**2 + (y_ball - closest_y)**2)

        if distance <= self.config.customization.BALL_RADIUS:
            ball_score = self.config.game_params.COLOR_TO_SCORE_2[self.config.game_params.ball_color]
            if ball_score == 'dead' and self.config.game_params.level >= 4:
                self.config.game_params.DEAD = True
                self._write_stats(ball_score, self.config.game_params.game_time)
                self.config.game_params.IS_BALL_IN_FRAME = False
                return True
            
            if ball_score == '2X' and self.config.game_params.level >= 2:
                self.config.game_params.point_multiplier = 2
                self.config.game_params.point_multiplier_time = time.time()
                self.config.game_params.multipliers_is_run = True
                
            if ball_score == '3X' and self.config.game_params.level >= 2:
                self.config.game_params.point_multiplier = 3
                self.config.game_params.point_multiplier_time = time.time()
                self.config.game_params.multipliers_is_run = True
                
            self.config.game_params.balls_popped += 1
            self.config.game_params.IS_BALL_IN_FRAME = False
            self.logger.record_log(message=f'Popping the balloon. Score: +{ball_score}', log_type='info')
            self._write_stats(ball_score, self.config.game_params.game_time)
            self.math_utils.get_combo()
            if isinstance(ball_score, str):
                numeric_score = 0
            else:
                numeric_score = ball_score
            points = (numeric_score + self.config.game_params.combo / 10) * self.config.game_params.point_multiplier
            self.config.game_params.score = self.config.game_params.score + np.ceil(points * 10) / 10
            self.config.game_params.total_score =  self.config.game_params.total_score + np.ceil(points * 10) / 10
            if self.update_level():
                self.music_manager.play_level_music()
            else:
                self.music_manager.play_ball_music()
            self.config.game_params.ball_position = None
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
        self.config.game_params.data_graphic_pop.append({
            'timestamp': round(game_time),
            'total_score': self.config.game_params.total_score,
            'level': self.config.game_params.level
        })
        self.config.game_params.popped_colors.append({
            'ball_color': self.config.game_params.COLOR_TO_NAME_COLOR[self.config.game_params.ball_color],
            'points_per_ball': ball_score,
            'timestamp': round(game_time),
            'ball_x': self.config.game_params.ball_position[0],
            'ball_y': self.config.game_params.ball_position[1],
            'combo': self.config.game_params.combo
        })
        return None
        
class GameBallMaker():
    """
        Class for generating balls in singleplayer and multiplayer modes
    """
    def __init__(self, config, logger):
        """Creates class objects and initializes the NumPy engine
            
        Args:
            config (Any): a class that stores objects of other classes for accessing them
            logger (Any): game logger
        """
        self.config = config
        self.logger = logger
        
        self.engine = self.config.game_params.engine
    
    def get_ball(self, bbox_face: tuple[int, int, int, int], frame_shape: tuple[int, int, int]) -> None:
        """We get the position and color for the new ball

        Args:
            bbox_face (tuple[int, int, int, int]): face position from mediapipe (face rectangle)
            frame_shape (tuple[int, int, int]): frame coordinates

        Returns:
            None: updates the required data in the dataclass
        """
        current_time = time.time()
        if self.config.game_params.level > 3:
            self.config.game_params.IS_BALL_IN_FRAME = False
        
        if not self.config.game_params.IS_BALL_IN_FRAME and current_time - self.config.game_params.spawn_time > self.config.game_params.new_cooldown:
            self.logger.record_log(message='Generating the position of the new ball', log_type='info')
            frame_height, frame_width = frame_shape[:2]
            
            x_face, y_face, width_face, height_face = bbox_face
            
            for _ in range(self.config.system.GENERATION_ATTEMPS):  
                ball_x = self.engine.integers(self.config.customization.BALL_RADIUS, frame_width - self.config.customization.BALL_RADIUS)
                ball_y = self.engine.integers(self.config.customization.BALL_RADIUS, frame_height - self.config.customization.BALL_RADIUS)

                closest_x = np.clip(ball_x, x_face, x_face + width_face)
                closest_y = np.clip(ball_y, y_face, y_face + height_face)
                distance = np.sqrt((ball_x - closest_x)**2 + (ball_y - closest_y)**2)

                if distance > self.config.customization.BALL_RADIUS + 10:
                    self.config.game_params.ball_position = (ball_x, ball_y)
                    self._get_valuable_ball_color()                                                
                    self.config.game_params.spawn_time = current_time
                    self.config.game_params.IS_BALL_IN_FRAME = True
        
        return None
    
    def get_ball_in_multiplayer(self, frame_shape: tuple[int, int, int]) -> bool:
        """Gets ball data in multiplayer mode

        Args:
            frame_shape (tuple[int, int, int]): frame coordinates

        Returns:
            bool: returns True if the ball was found and False if it was not found.
        """
        if self.config.game_params.level > 3:
            self.config.game_params.IS_BALL_IN_FRAME = False
        
        if self.config.game_params.IS_BALL_IN_FRAME:
            return False

        current_time = time.time()
        if current_time - self.config.game_params.spawn_time <= self.config.game_params.new_cooldown:
            return False

        faces = self.config.game_params.multiplayer_faces
        if not faces:
            return False

        for attempt in range(self.config.system.GENERATION_ATTEMPS):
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
                        if dist <= self.config.customization.BALL_RADIUS:
                            safe = False
                            break
                    if safe:
                        self.config.game_params.ball_position = (bx, by)
                        self._get_valuable_ball_color()
                        self.config.game_params.spawn_time = current_time
                        self.config.game_params.IS_BALL_IN_FRAME = True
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

        for _ in range(self.config.system.GENERATION_ATTEMPS):
            bx = self.engine.integers(self.config.customization.BALL_RADIUS, w - self.config.customization.BALL_RADIUS)
            by = self.engine.integers(self.config.customization.BALL_RADIUS, h - self.config.customization.BALL_RADIUS)

            closest_x = np.clip(bx, x_f, x_f + w_f)
            closest_y = np.clip(by, y_f, y_f + h_f)
            dist = np.hypot(bx - closest_x, by - closest_y)

            if dist > self.config.customization.BALL_RADIUS + 10:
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
            ball_color = tuple(self.engine.choice(self.config.game_params.BALL_COLORS, p=self.config.customization.WEIGHTS).tolist())
            ball_name_color = self.config.game_params.COLOR_TO_NAME_COLOR[ball_color]
            if self.config.game_params.level < 2:
                while ball_name_color in ('black', 'cyan', 'pink'):
                    ball_color = tuple(self.engine.choice(self.config.game_params.BALL_COLORS, p=self.config.customization.WEIGHTS).tolist())
                    ball_name_color = self.config.game_params.COLOR_TO_NAME_COLOR[ball_color]
            if self.config.game_params.level < 4:
                while ball_name_color == 'black':
                    ball_color = tuple(self.engine.choice(self.config.game_params.BALL_COLORS, p=self.config.customization.WEIGHTS).tolist())
                    ball_name_color = self.config.game_params.COLOR_TO_NAME_COLOR[ball_color]
            if self.config.game_params.multipliers_is_run and (ball_name_color == 'cyan' or ball_name_color == 'pink') and self.config.game_params.level >= 2:
                while ball_name_color == 'cyan' or ball_name_color == 'pink':
                    ball_color = tuple(self.engine.choice(self.config.game_params.BALL_COLORS, p=self.config.customization.WEIGHTS).tolist())
                    ball_name_color = self.config.game_params.COLOR_TO_NAME_COLOR[ball_color]       
            self.config.game_params.ball_color = ball_color
            return None
        except Exception as e:
            self.logger.record_log(message=f'An unknown error occurred: {e}', log_type='error')
            raise RuntimeError(f'An unknown error occurred: {e}')