from pygame import mixer
from config.config import GameConstants

class MusicManager():
    def __init__(self):
        self.constant_parser = GameConstants()
        self.VOLUME = self.constant_parser.VOLUME
        self.BOMB_VOLUME = 1
        self.PATH_BALL_MUSIC = self.constant_parser.PATH_TO_AUDIO_BALLON_FILE
        self.PATH_LEVEL_MUSIC = self.constant_parser.PATH_TO_AUDIO_LEVEL_UP_FILE
        self.PATH_BOMB = self.constant_parser.PATH_TO_AUDIO_BOOM_BOMB_FILE
        self.is_pygame_init = False
        
        if not self.is_pygame_init:
            self.pygame_mixer_init()
        
    def pygame_mixer_init(self) -> None:
        mixer.init()
        return None
        
    def play_ball_music(self) -> None:
        sound = mixer.Sound(self.PATH_BALL_MUSIC)
        sound.set_volume(self.VOLUME)
        sound.play()
        return None
    
    def play_level_music(self) -> None:
        sound = mixer.Sound(self.PATH_LEVEL_MUSIC)
        sound.set_volume(self.VOLUME)
        sound.play()
        return None
    
    def play_dead_bomb(self) -> None:
        sound = mixer.Sound(self.PATH_LEVEL_MUSIC)
        sound.set_volume(self.BOMB_VOLUME)
        sound.play()
        return None