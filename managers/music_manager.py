from config.config import PATHS, GameParams, CustomizationGame
from utils.utils import CreateGameLogger

from pygame import mixer

class MusicManager():
    """
        A class for working with pygame.mixer (music) in a game
    """
    def __init__(self):
        """
            Initializes the necessary class objects, variables and constants
        """
        self.logger = CreateGameLogger()
        self.paths_parser = PATHS()
        self.params_parser = GameParams()
        self.customization_parser = CustomizationGame()
        
        self.VOLUME = self.customization_parser.VOLUME
        self.BOMB_VOLUME = 1
        self.pygame_is_not_init = self.params_parser.pygame_is_not_init
        
        self.PATH_BALL_MUSIC = self.paths_parser.PATH_TO_AUDIO_BALLON_FILE
        self.PATH_LEVEL_MUSIC = self.paths_parser.PATH_TO_AUDIO_LEVEL_UP_FILE
        self.PATH_BOMB = self.paths_parser.PATH_TO_AUDIO_BOOM_BOMB_FILE
        
        if self.pygame_is_not_init:
            self.pygame_mixer_init()
            self.params_parser.pygame_is_not_init = self.pygame_is_not_init
        
    def pygame_mixer_init(self) -> None:
        """Initializes the pygame mixer to play sounds

        Returns:
            None: initializes pygame.mixer and changes the value in the flag to True
        """
        mixer.init()
        self.pygame_is_not_init = False
        self.logger.record_log(message='Pygame has been initialized', log_type='info')
        return None
        
    def play_ball_music(self) -> None:
        """Plays the music of a balloon bursting
        
        Raises:
            RuntimeError: unknown errors

        Returns: 
            None: music is playing 
        """
        try:
            sound = mixer.Sound(self.PATH_BALL_MUSIC)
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
            sound = mixer.Sound(self.PATH_LEVEL_MUSIC)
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
            sound = mixer.Sound(self.PATH_BOMB)
            sound.set_volume(self.BOMB_VOLUME)
            sound.play()
            return None
        except Exception as e:
            self.logger.record_log(message=f'An unknown error occurred: {e}', log_type='error')
            raise RuntimeError(f'An unknown error occurred: {e}')