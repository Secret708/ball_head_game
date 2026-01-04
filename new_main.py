from core.main_manager import MainManager, GameBallMaker, GameUpdater
from core.mediapipe_manager import MediapipeManager

from managers.valudate_manager import GameParamsValidator
from managers.music_manager import MusicManager
from managers.graphics_manager import GraphicsCreator
from managers.json_manager import JsonCreator, JsonLoader, JsonUpdater
from managers.constant_manager import ConstantsLoader

from utils.utils import CreateGameLogger
from utils.paths_utils import PathsCreator, PathsModer
from utils.engine_utils import SeedUtils, EngineUtils

from config.config import Preloading, SystemGameCustomization

class BallHeadGame():
    def __init__(self):
        self.logger = CreateGameLogger()
        self.logger.get_logger()
        
        self.preloading_params = Preloading()
        if self.preloading_params.IS_LOAD_CONSTANTS:
            self.constant_loader = ConstantsLoader()
            self.constant_loader.load_constants()
        if self.preloading_params.IS_LOAD_DATA_FOR_GAME:
            self.json_loader = JsonLoader()
            self.json_loader.load_json_data()
        if self.preloading_params.IS_LOAD_SEED:
            self.seed_utils = SeedUtils()
            self.seed_utils.load_seed()
        self.engine_utils = EngineUtils()
        if self.preloading_params.IS_LOAD_NUMPY_ENGINE:
            self.engine_utils.load_engine()
        else:
            self.engine_utils.create_engine()          
        
        self.system_parser = SystemGameCustomization()
        
        self.paths_creator = PathsCreator()
        self.paths_creator.create_init_paths()
        self.paths_moder = PathsModer()
        self.paths_moder.get_path_mode(mode=self.system_parser.GAME_MODE)
        
        self.all_params_validator = GameParamsValidator()
        self.all_params_validator.validation()         
            
        self.music_manager = MusicManager()
        self.music_manager.pygame_mixer_init()
        
        self.json_creator = JsonCreator()
        self.Json_updater = JsonUpdater()

        self.graphics_manager = GraphicsCreator()
        
    def run_game_cycle(self):
        pass