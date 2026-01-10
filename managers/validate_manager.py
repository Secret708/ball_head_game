from utils.game_utils import GameInitializationUtils

from pathlib import Path

class GameParamsValidator():
    """
        A class for validating constants that have been changed by the user
    """
    def __init__(self, config, logger):
        """Initialize the required class objects

        Args:
            config (Any): a class that stores objects of other classes for accessing them
            logger (Any): game logger
        """
        self.config = config
        self.logger = logger
        self.game_init_utils = GameInitializationUtils(self.config, self.logger)
    
    def _validate_paths(self) -> bool:
        """Check path validation

        Raises:
            ValueError: if duplicates of some paths are found
            ValueError: if the paths do not match their original extension
            ValueError: if PATH_MODE is equal to anything during the validation period other than 'unknown'
            RuntimeError: unexpected errors

        Returns:
            bool: returns True if the paths are validated
        """
        try:
            files_names = self.config.paths._get_all_paths()
            extensions_paths = self.config.paths._get_file_extension()
            if len(files_names) == len(set(files_names)):
                self.logger.record_log(message='No duplicates found. Continuing to check the paths', log_type='info')
            else:
                self.logger.record_log(message='Duplicate paths detected', log_type='critical')
                raise ValueError("Duplicate paths detected. Remove the duplicates and restart the game")
        
            for filename, ext in zip(files_names, extensions_paths):
                if Path(filename).suffix == ext:
                    pass
                else:
                    self.logger.record_log(message='The paths specified by the user do not have corresponding extensions', log_type='error')
                    raise ValueError('The paths specified by the user do not have corresponding extensions')
            
            if not (self.config.paths.PATH_MODE in ('multiplayer_mode', 'singleplayer_mode', 'time_mode')):
                self.logger.record_log(message='PATH_MODE must ALWAYS be uncknown when initialized', log_type='critical')
                raise ValueError('PATH_MODE must ALWAYS be multiplayer_mode or singleplayer_mode or time_mode when initialized')
                
            return True
            
        except Exception as e:
            self.logger.record_log(message=f'An unexpected error occurred: {e}', log_type='error')
            raise RuntimeError(f'Validation failed because an unexpected error occurred: {e}')
            
    def _validate_customisation_game(self) -> bool:
        """Checks game customization constants

        Raises:
            ValueError: if THICKNESS_LINE is less than 0 or greater than 10
            ValueError: if BALL_RADIUS is less than 0 or greater than 200
            ValueError: if MIN_BALL_RADIUS is less than 0 or greater than 50
            ValueError: if THICKNESS_TEXT is less than 0 or greater than 20
            ValueError: if TEXT_SIZE is less than 0 or greater than 3
            ValueError: if HITBOX_PERCENTAGES is less than 0 or greater than 0.5
            ValueError: if COMBO_MAX_TIMESTAMP is less than 0 or greater than 2
            RuntimeError: unexpected errors

        Returns:
            bool: If the constants are validated, returns True
        """
        try:
            if not (0 < self.config.customization.THICKNESS_LINE < 10):
                self.logger.record_log(message='THICKNESS_LINE must be less than 10', log_type='error')
                raise ValueError('THICKNESS_LINE must be less than 10')
            
            if not (0 < self.config.customization.BALL_RADIUS < 200):
                self.logger.record_log(message='BALL_RADIUS must be less than 200', log_type='error')
                raise ValueError('BALL_RADIUS must be less than 200')
            
            if not (0 < self.config.customization.MIN_BALL_RADIUS < 50):
                self.logger.record_log(message='MIN_BALL_RADIUS must be less than 50', log_type='error')
                raise ValueError('MIN_BALL_RADIUS must be less than 50')
            
            if not (0 < self.config.customization.THICKNESS_TEXT < 20):
                self.logger.record_log(message='THICKNESS_TEXT must be less than 20', log_type='error')
                raise ValueError('THICKNESS_TEXT must be less than 20')
            
            if not (0.0 < self.config.customization.TEXT_SIZE < 3.0):
                self.logger.record_log(message='TEXT_SIZE must be less than 3', log_type='error')
                raise ValueError('TEXT_SIZE must be less than 3')
            
            if not (0.0 < self.config.customization.HITBOX_PERCENTAGES < 0.5):
                self.logger.record_log(message='HITBOX_PERCENTAGES must be less 0.5', log_type='error')
                raise ValueError('HITBOX_PERCENTAGES must be less 0.5')
            
            if sum(self.config.customization.WEIGHTS) != 1.0:
                self.logger.record_log(message='WEIGHTS are not normalized. I am starting normalization', log_type='warning')
                total = sum(self.config.customization.WEIGHTS)
                self.config.customization.WEIGHTS = [w / total for w in self.config.customization.WEIGHTS]
                self.logger.record_log(message='WEIGHTS have been normalized', log_type='info')
                
            if not (0.0 < self.config.customization.COMBO_MAX_TIMESTAMP < 2.0):
                self.logger.record_log(message='COMBO_MAX_TIMESTAMP must be less than 2 seconds', log_type='error')
                raise ValueError('COMBO_MAX_TIMESTAMP must be less than 2 seconds')
            
            if not (0.0 <= self.config.customization.VOLUME <= 1.0):
                self.logger.record_log(message='VOLUME should not be greater than 1. Your VOLUME has been reset to its original value', log_type='warning')
                self.config.customization.VOLUME = 0.3
                
            return True
            
        except Exception as e:
            self.logger.record_log(message=f'An unexpected error occurred: {e}', log_type='error')
            raise RuntimeError(f'Validation failed because an unexpected error occurred: {e}')
        
    def _validation_system_customisation(self) -> bool:
        """Checks the validation of system constants

        Raises:
            ValueError: if GAME_MODE is not equal to 'singleplayer', 'multiplayer', or 'time_mode'
            ValueError: if MAX_TEST is less than 0 or greater than 20
            ValueError: if CAMERA_INDEX is not suitable and the program could not find another one for the camera to work with
            ValueError: if FRAME_WIDTH and FRAME_HEIGHT are larger than the monitor size
            ValueError: if TRACKING_RANGE is less than 0 or greater than 2
            ValueError: if MIN_DETECTION_CONFIDENCE is less than 0 or greater than 1.0
            ValueError: if BALL_SPAWN_COOLDOWN is less than 0 or greater than 2
            ValueError: if BALL_RADIUS_INCREMENT is less than 0 or greater than 20
            ValueError: if GENERATION_ATTEMPS is less than 0 or greater than 1000
            ValueError: if POINTS_PER_LEVEL is less than 0 or greater than 100
            ValueError: if LEVEL_UP_INCREMENT is less than 0 or greater than 20
            ValueError: if WEIGHTS_INCREMENT is less than 0 or greater than 0.3
            ValueError: if MULTIPLIER_TIME_FOR_END is less than 0 or greater than 30
            ValueError: if MAX_FACES_IN_MULTIPLAYER is less than 0 or greater than 10
            RuntimeError: unexpected errors

        Returns:
            bool: If the constants are validated, returns True
        """
        try:
            if not (self.config.system.GAME_MODE in ('singleplayer', 'multiplayer', 'time_mode')):
                self.logger.record_log(message="GAME_MODE must be 'singleplayer' or 'multiplayer' or 'time_mode'", log_type='error')
                raise ValueError("GAME_MODE must be 'singleplayer' or 'multiplayer' or 'time_mode'")
            
            if not (0 < self.config.system.MAX_TEST < 20):
                self.logger.record_log(message='MAX_TEST must be less than 20', log_type='error')
                raise ValueError('MAX_TEST must be less than 20')
            
            available_cams = self.game_init_utils.list_available_cameras()
            if not (self.config.system.CAMERA_INDEX in available_cams):
                self.logger.record_log(message='CAMERA_INDEX one you specified is not suitable', log_type='warning')
                if available_cams is not None:
                    self.logger.record_log(message=f'I am setting the available CAMERA_INDEX: {available_cams[0]}', log_type='warning')
                    self.config.system.CAMERA_INDEX = int(available_cams[0])
                else:
                    self.logger.record_log(message='A valid CAMERA_INDEX was not found', log_type='error')
                    raise ValueError('A valid CAMERA_INDEX was not found')
            
            SRC_WIDTH, SRC_HEIGHT = self.game_init_utils.get_monitor_size()
            if self.config.system.FRAME_WIDTH > SRC_WIDTH or self.config.system.FRAME_HEIGHT > SRC_HEIGHT:
                self.logger.record_log(message='FRAME_WIDTH or FRAME_HEIGHT cant be that big', log_type='error')
                raise ValueError('FRAME_WIDTH or FRAME_HEIGHT cant be that big')
            
            if not (0 < self.config.system.TRACKING_RANGE < 2):
                self.logger.record_log(message='TRACKING_RANGE must be less than or equal to 1', log_type='error')
                raise ValueError('TRACKING_RANGE must be less than or equal to 1')

            if not (0 < self.config.system.MIN_DETECTION_CONFIDENCE < 1.0):
                self.logger.record_log(message='MIN_DETECTION_CONFIDENCE must be less than 1', log_type='error')
                raise ValueError('MIN_DETECTION_CONFIDENCE must be less than 1')
            
            if not (0 < self.config.system.BALL_SPAWN_COOLDOWN < 2):
                self.logger.record_log(message='BALL_SPAWN_COOLDOWN must be less 2 second', log_type='error')
                raise ValueError('BALL_SPAWN_COOLDOWN must be less 2 second')
            
            if not (0 < self.config.system.BALL_RADIUS_INCREMENT < 20):
                self.logger.record_log(message='BALL_RADIUS_INCREMENT must be less than 20', log_type='error')
                raise ValueError('BALL_RADIUS_INCREMENT must be less than 20')
            
            if not (0 < self.config.system.GENERATION_ATTEMPS < 1000):
                self.logger.record_log(message='GENERATION_ATTEMPS must be less than 1000', log_type='error')
                raise ValueError('GENERATION_ATTEMPS must be less than 1000')
            
            if not (0 < self.config.system.POINTS_PER_LEVEL < 100):
                self.logger.record_log(message='POINTS_PER_LEVEL must be less than 100', log_type='error')
                raise ValueError('POINTS_PER_LEVEL must be less than 100')
            
            if not (0 < self.config.system.LEVEL_UP_INCREMENT < 20):
                self.logger.record_log(message='LEVEL_UP_INCREMENT must be less than 20', log_type='error')
                raise ValueError('LEVEL_UP_INCREMENT must be less than 20')
            
            if not (0.0 < self.config.system.WEIGHTS_INCREMENT < 0.3):
                self.logger.record_log(message='WEIGHTS_INCREMENT must be less than 0.3', log_type='error')
                raise ValueError('WEIGHTS_INCREMENT must be less than 0.3')
            
            if not (0 < self.config.system.MULTIPLIER_TIME_FOR_END < 30):
                self.logger.record_log(message='MULTIPLIER_TIME_FOR_END must be less than 30', log_type='error')
                raise ValueError('MULTIPLIER_TIME_FOR_END must be less than 30')
            
            if not (0 < self.config.system.MAX_FACES_IN_MULTIPLAYER < 10):
                self.logger.record_log(message='MAX_FACES_IN_MULTIPLAYER must be less than 10', log_type='error')
                raise ValueError('MAX_FACES_IN_MULTIPLAYER must be less than 10')
            
            if not (0 < self.config.system.SEED < 1000000):
                self.logger.record_log(message='SEED must be less than 1000000. I put None')
                self.config.system.SEED = None
                
            return True
        except Exception as e:
            self.logger.record_log(message=f'An unexpected error occurred: {e}', log_type='error')
            raise RuntimeError(f'Validation failed because an unexpected error occurred: {e}')
        
    def validation(self) -> None:
        """Calls methods to validate constants and methods

        Raises:
            ValueError: if the paths are not validated
            ValueError: if customization constants are not validated
            ValueError: if system constants are not validated

        Returns:
            None: Checks validation and raises errors
        """
        if self._validate_paths():
            self.logger.record_log(message='The paths have been successfully validated', log_type='info')
        else:
            self.logger.record_log(message='The paths were not validated', log_type='error')
            raise ValueError('The paths were not validated')
        
        if self._validate_customisation_game():
            self.logger.record_log(message='Customization constants have successfully passed validation', log_type='info')
        else:
            self.logger.record_log(message='Customization constants did not pass validation', log_type='error')
            raise ValueError('Customization constants did not pass validation')
        
        if self._validation_system_customisation():
            self.logger.record_log(message='System Customization constants have successfully passed validation', log_type='info')
        else:
            self.logger.record_log(message='System Customization constants have not passed validation', log_type='error')
            raise ValueError('System Customization constants have not passed validation')
        return None
