from managers.valudate_manager import GameParamsValidator
from utils.utils import CreateGameLogger

class BallHeadGame():
    def __init__(self):
        self.logger = CreateGameLogger()
        self.logger.get_logger()
        self.all_params_validator = GameParamsValidator()
        
        self.all_params_validator.validation()
        
    def run_game_cycle(self):
        pass