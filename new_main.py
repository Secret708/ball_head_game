from managers.valudate_manager import GameParamsValidator
from managers.music_manager import MusicManager

from utils.utils import CreateGameLogger

class BallHeadGame():
    def __init__(self):
        self.logger = CreateGameLogger()
        self.all_params_validator = GameParamsValidator()
        self.music_manager = MusicManager()
        
        self.logger.get_logger()
        self.all_params_validator.validation()
        self.music_manager.pygame_mixer_init()
        
    def run_game_cycle(self):
        pass