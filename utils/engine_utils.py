from config.config import PATHS, SystemGameCustomization, Preloading
from utils.utils import CreateGameLogger

from pathlib import Path
import pickle as pkl
import numpy as np

class EngineUtils():
    """
        A class for working with the NumPy engine (saving state, loading state, creating an engine)
    """
    def __init__(self):
        """
            Initializes the necessary variables and creates file paths required for correct operation 
            of the engine utilities
        """
        self.paths_parser = PATHS()
        self.logger = CreateGameLogger()
        self.system_game_customization = SystemGameCustomization()
        self.preloading_parser = Preloading()
        
        self.GAME_DATA_DIR = Path(self.paths_parser.PATH_TO_FOLDER_FOR_STORING_JSON)
        self.PATH_MODE = self.paths_parser.PATH_MODE
        self.PATH_TO_SAVE_ENGINE = self.paths_parser.PATH_TO_SAVE_NUMPY_ENGINE
        
        self.path_to_save_engine = Path(self.GAME_DATA_DIR / self.PATH_MODE / self.PATH_TO_SAVE_ENGINE)
        
        self.SEED = self.system_game_customization.SEED
        if self.SEED == 42:
            self.SEED = None
        self.IS_LOAD_NUMPY_ENGINE = self.preloading_parser.IS_LOAD_NUMPY_ENGINE        
        self.engine = None
        
    def create_engine(self) -> None:
        """Сreates a numpy engine based on SEED

        Returns:
            None: Save the engine to a variable for further use
        """
        if self.load_engine():
            return None

        if self.SEED is None:
            self.engine = np.random.default_rng()
            self.logger.record_log(message='Numpy engine has been created with random SEED', log_type='info')
        else:
            self.engine = np.random.default_rng(seed=self.SEED)
            self.logger.record_log(message=f'Numpy engine has been created with SEED: {self.SEED}', log_type='info')
            
        return None
    
    def load_engine(self) -> bool:
        """Loading the state engine from a pickle file

        Returns:
            bool: Save the loaded engine to a variable and return True if there were no errors during the loading process
        """
        if self.IS_LOAD_NUMPY_ENGINE:
            try:
                with open(self.path_to_save_engine, 'rb') as eng_state:
                    self.engine = pkl.load(eng_state)  
                    self.logger.record_log(message=f'The engine state has been loaded from file: {self.path_to_save_engine}', log_type='info')
                    return True
            except Exception as e:
                self.logger.record_log(message=f'Error: {e}', log_type='warning')
                return False
        else:
            return False
    
    def save_engine(self) -> None:
        """Saves the used Engine state to a file

        Returns:
            None: Saves the used Engine state to a file
        """
        with open(self.path_to_save_engine, 'wb') as eng_state:
            pkl.dump(self.engine, eng_state)
            
        self.logger.record_log(message=f'The Numpy engine has been saved in file: {self.path_to_save_engine}', log_type='info')
        return None
    
class SeedUtils():
    """
        A class for working with SEED for the NumPy engine
    """
    def __init__(self):
        """
            Initializes required variables, constants, and class objects
        """
        self.logger = CreateGameLogger()
        self.system_game_customization = SystemGameCustomization()
        self.preloading_parser = Preloading()
        self.paths_parser = PATHS()
        
        self.GAME_DATA_DIR = Path(self.paths_parser.PATH_TO_FOLDER_FOR_STORING_JSON)
        self.PATH_MODE = self.paths_parser.PATH_MODE
        self.PATH_TO_SAVE_NUMPY_SEED = self.paths_parser.PATH_TO_SAVE_NUMPY_SEED
        
        self.path_to_save_seed= Path(self.GAME_DATA_DIR / self.PATH_MODE / self.PATH_TO_SAVE_NUMPY_SEED)
        
        self.IS_LOAD_SEED = self.preloading_parser.IS_LOAD_SEED
        self.SEED = self.system_game_customization.SEED
        if self.SEED == 42:
            self.SEED = None
        self.load_seed()
    
    def save_seed(self) -> None:
        """Saves the used SEED to a file

        Returns:
            None: Saves the used SEED to a file
        """
        with open(self.path_to_save_seed, 'w') as f:
            if self.SEED is None:
                f.write('None')
                self.logger.record_log(message=f'SEED has been saved as "None" in file: {self.path_to_save_seed}', log_type='info')
            else:
                f.write(str(self.SEED))
                self.logger.record_log(message=f'SEED has been saved as {self.SEED} in file: {self.path_to_save_seed}', log_type='info')
                
        return None
    
    def load_seed(self) -> None:
        """Downloading the SEED from the file

        Returns:
            None: Save the loaded SEED to a variable for further use
        """
        
        if self.IS_LOAD_SEED:
            try:
                with open(self.path_to_save_seed, 'r') as f:
                    line = f.readline().strip()
                    if line == 'None':
                        self.SEED = None
                    else:
                        self.SEED = int(line)
                    return None
            except Exception as e:
                self.logger.record_log(message=f'Error: {e}', log_type='warning')
                return None
        return None