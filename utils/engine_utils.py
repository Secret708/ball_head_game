from pathlib import Path
import pickle as pkl
import numpy as np

class EngineUtils():
    """
        A class for working with the NumPy engine (saving state, loading state, creating an engine)
    """
    def __init__(self, config, logger):
        """Initializes the necessary variables and creates file paths required for correct operation 
            of the engine utilities
        
        Args:
            config (Any): a class that stores objects of other classes for accessing them
            logger (Any): game logger
        """
        self.config = config
        self.logger = logger
        
        self.GAME_DATA_DIR = Path(self.config.paths.PATH_TO_FOLDER_FOR_STORING_JSON)
        self.PATH_MODE = self.config.paths.PATH_MODE
        self.PATH_TO_SAVE_ENGINE = self.config.paths.PATH_TO_SAVE_NUMPY_ENGINE
        
        self.path_to_save_engine = Path(self.GAME_DATA_DIR / self.PATH_MODE / self.PATH_TO_SAVE_ENGINE)
        
        self.config.system.SEED
        if self.config.system.SEED == 42:
            self.config.system.SEED = None
        self.IS_LOAD_NUMPY_ENGINE = self.config.preloading.IS_LOAD_NUMPY_ENGINE        
        
    def create_engine(self) -> None:
        """Сreates a numpy engine based on SEED

        Returns:
            None: Save the engine to a variable for further use
        """
        if self.load_engine():
            return None

        if self.config.system.SEED is None:
            self.config.game_params.engine = np.random.default_rng()
            self.logger.record_log(message='Numpy engine has been created with random SEED', log_type='info')
        else:
            self.config.game_params.engine = np.random.default_rng(seed=self.config.system.SEED)
            self.logger.record_log(message=f'Numpy engine has been created with SEED: {self.config.system.SEED}', log_type='info')
            
        return None
    
    def load_engine(self) -> bool:
        """Loading the state engine from a pickle file

        Returns:
            bool: Save the loaded engine to a variable and return True if there were no errors during the loading process
        """
        if self.IS_LOAD_NUMPY_ENGINE:
            try:
                with open(self.path_to_save_engine, 'rb') as eng_state:
                    self.config.game_params.engine = pkl.load(eng_state)  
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
            pkl.dump(self.config.game_params.engine, eng_state)
            
        self.logger.record_log(message=f'The Numpy engine has been saved in file: {self.path_to_save_engine}', log_type='info')
        return None
    
class SeedUtils():
    """
        A class for working with SEED for the NumPy engine
    """
    def __init__(self, config, logger):
        """Initializes required variables, constants, and class objects
        
        Args:
            config (Any): a class that stores objects of other classes for accessing them
            logger (Any): game logger
        """
        self.config = config
        self.logger = logger
        
        self.GAME_DATA_DIR = Path(self.config.paths.PATH_TO_FOLDER_FOR_STORING_JSON)
        self.PATH_MODE = self.config.paths.PATH_MODE
        self.PATH_TO_SAVE_NUMPY_SEED = self.config.paths.PATH_TO_SAVE_NUMPY_SEED
        
        self.path_to_save_seed= Path(self.GAME_DATA_DIR / self.PATH_MODE / self.PATH_TO_SAVE_NUMPY_SEED)
        
        self.IS_LOAD_SEED = self.config.preloading.IS_LOAD_SEED
        if self.config.system.SEED == 42:
            self.config.system.SEED = None
        self.load_seed()
    
    def save_seed(self) -> None:
        """Saves the used SEED to a file

        Returns:
            None: Saves the used SEED to a file
        """
        with open(self.path_to_save_seed, 'w') as f:
            if self.config.system.SEED is None:
                f.write('None')
                self.logger.record_log(message=f'SEED has been saved as "None" in file: {self.path_to_save_seed}', log_type='info')
            else:
                f.write(str(self.config.system.SEED))
                self.logger.record_log(message=f'SEED has been saved as {self.config.system.SEED} in file: {self.path_to_save_seed}', log_type='info')
                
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
                        self.config.system.SEED = None
                    else:
                        self.config.system.SEED = int(line)
                    return None
            except Exception as e:
                self.logger.record_log(message=f'Error: {e}', log_type='warning')
                return None
        return None