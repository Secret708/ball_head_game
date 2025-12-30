from config.config import GameParams, SystemGameCustomization, CustomizationGame
from utils.utils import CreateGameLogger
from utils.game_utils import MathGameUtils
from managers.music_manager import MusicManager
# from utils.engine_utils import 

import numpy as np
import time

class MainManager():
    def __init__(self):
        pass
    
class GameUpdater():
    """
        Class for leveling up in the game
    """
    def __init__(self):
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
        """
            Updates all game parameters, adding updated versions to the data class
        """
        self.params_parser.level = self.level
        self.params_parser.score = self.score
        self.system_params.POINTS_PER_LEVEL = self.POINTS_PER_LEVEL 
        self.customization_parser.WEIGHTS = self.WEIGHTS
        self.customization_parser.BALL_RADIUS = self.BALL_RADIUS
        self.params_parser.new_cooldown = self.new_cooldown
        self.params_parser.level_stats = self.level_stast
        self.logger.record_log(message='Game parameters have been changed during a level update', log_type='info')
        
    def is_touch_ball(self) -> bool:
        """_summary_

        Returns:
            bool: _description_
        """
        if self.ball_position is None:
            return False

        x_ball, y_ball = self.ball_position
        x_face, y_face, w_face, h_face = self.params_parser.bbox

        closest_x = np.clip(x_ball, x_face, x_face + w_face)
        closest_y = np.clip(y_ball, y_face, y_face + h_face)

        distance = np.sqrt((x_ball - closest_x)**2 + (y_ball - closest_y)**2)

        if distance <= self.BALL_RADIUS:
            ball_score = self.COLORS_TO_SCORE[self.ball_color]
            if ball_score == 'dead' and self.level >= 4:
                self.params_parser.DEAD = True
                self.params_parser.IS_BALL_IN_FRAME = False
                return True
            
            if ball_score == '2X' and self.level >= 2:
                self.params_parser.point_multiplier = 2
                self.params_parser.point_multiplier_time = time.time()   
                self.params_parser.IS_MULTIPLAYER = True
                
            if ball_score == '3X' and self.level >= 2:
                self.params_parser.point_multiplier = 3
                self.params_parser.point_multiplier_time = time.time()
                self.params_parser.IS_MULTIPLAYER = True
                
            self.balls_popped += 1
            self.params_parser.IS_BALL_IN_FRAME = False
            self.logger.record_log(message=f'Popping the balloon. Score: +{ball_score}', log_type='info')
            self._write_stats(ball_score, self.params_parser.game_time)
            self.math_utils.get_combo()
            points = (ball_score + self.params_parser.combo / 10) * self.params_parser.point_multiplier
            score = self.score + np.ceil(points * 10) / 10
            total_score =  self.total_score + np.ceil(points * 10) / 10
            self.params_parser.score = score
            self.params_parser.total_score = total_score
            if self.update_level(self.params_parser.game_time):
                self.music_manager.play_level_music()
            else:
                self.music_manager.play_ball_music()
            self.params_parser.ball_position = None
            self.logger.record_log(message='I am entering data for plotting', log_type='info')
            return True
        return False
    
    def _write_stats(self, ball_score: int, game_time: int=1) -> None:
        """_summary_

        Args:
            ball_score (int): _description_
            game_time (int, optional): _description_. Defaults to 1.

        Returns:
            _type_: _description_
        """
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
        
class GameBallMaker():
    def __init__(self):
        self.engine = None
    
    def get_ball(self):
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
    
    def get_ball_in_multiplayer(self):
        pass
    
    def _generate_ball_candidate(self):
        pass
    
    def _is_valuable_ball_color(self, ball_color) -> bool:
        pass