from config.config import GameParams, SystemGameCustomization, CustomisationGame
from utils.utils import CreateGameLogger
from utils.game_utils import MathGameUtils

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
        self.customization_parser = CustomisationGame()
        self.math_utils = MathGameUtils()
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
                self.update_level_params()
            else:
                return True
        else:
            return False
                
    def update_level_params(self) -> None:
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