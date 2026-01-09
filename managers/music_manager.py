from pygame import mixer
from pathlib import Path

class MusicManager():
    """
        A class for working with pygame.mixer (music) in a game
    """
    def __init__(self, config, logger):
        """Initializes the necessary class objects, variables and constants
        
        Args:
            config (Any): a class that stores objects of other classes for accessing them
            logger (Any): game logger
        """
        self.config = config
        self.logger = logger
        
        self.VOLUME = self.config.customization.VOLUME
        self.BOMB_VOLUME = 1
        
        self.PATH_TO_FOLDER_FOR_STORING_SOUNDS = self.config.paths.PATH_TO_FOLDER_FOR_STORING_SOUNDS
        self.PATH_BALL_MUSIC = self.config.paths.PATH_TO_AUDIO_BALLON_FILE
        self.PATH_LEVEL_MUSIC = self.config.paths.PATH_TO_AUDIO_LEVEL_UP_FILE
        self.PATH_BOMB = self.config.paths.PATH_TO_AUDIO_BOOM_BOMB_FILE
        
    def pygame_mixer_init(self) -> None:
        """Initializes the pygame mixer to play sounds

        Returns:
            None: initializes pygame.mixer and changes the value in the flag to True
        """
        if self.config.game_params.pygame_is_not_init:
            mixer.init()
            self.logger.record_log(message='Pygame has been initialized', log_type='info')
            self.config.game_params.pygame_is_not_init = False
        return None
        
    def play_ball_music(self) -> None:
        """Plays the music of a balloon bursting
        
        Raises:
            RuntimeError: unknown errors

        Returns: 
            None: music is playing 
        """
        try:
            sound = mixer.Sound(Path(self.PATH_TO_FOLDER_FOR_STORING_SOUNDS) / self.PATH_BALL_MUSIC)
            sound.set_volume(self.VOLUME)
            sound.play()
            return None
        except Exception as e:
            self.logger.record_log(message=f'An unknown error occurred: {e}', log_type='error')
            raise RuntimeError(f'An unknown error occurred: {e}')
            
    def play_level_music(self) -> None:
        """Plays level up music
        
        Raises:
            RuntimeError: unknown errors

        Returns:
            None: music is playing
        """
        try:
            sound = mixer.Sound(Path(self.PATH_TO_FOLDER_FOR_STORING_SOUNDS) / self.PATH_LEVEL_MUSIC)
            sound.set_volume(self.VOLUME)
            sound.play()
            return None
        except Exception as e:
            self.logger.record_log(message=f'An unknown error occurred: {e}', log_type='error')
            raise RuntimeError(f'An unknown error occurred: {e}')
    
    def play_dead_bomb(self) -> None:
        """Plays the music of a balloon bomb bursting

        Raises:
            RuntimeError: unknown errors
        
        Returns:
            None: music is playing
        """
        try:
            sound = mixer.Sound(Path(self.PATH_TO_FOLDER_FOR_STORING_SOUNDS) / self.PATH_BOMB)
            sound.set_volume(self.BOMB_VOLUME)
            sound.play()
            return None
        except Exception as e:
            self.logger.record_log(message=f'An unknown error occurred: {e}', log_type='error')
            raise RuntimeError(f'An unknown error occurred: {e}')