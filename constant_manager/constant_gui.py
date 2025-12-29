import customtkinter as ctk

from config.config import ApplicationParams
from utils.utils import CreateAppLogger

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.application_parser = ApplicationParams()
        self.app_logger = CreateAppLogger()
        self.application_color = 'light'
        self.default_theme = 'blue'
        
        ctk.set_appearance_mode(self.application_color)
        ctk.set_default_color_theme(self.default_theme)
        self.app_logger.record_log(f'The {self.application_color} theme has been set', 'info')
        
        self.title('Constants Settings')
        self.geometry(str(f'{self.application_parser.WIDTH}x{self.application_parser.HEIGHT}'))
        
    def change_theme(self, event=None) -> None:
        value = self.slider.get()
        target_is_dark = value >= 0.5
        
        if target_is_dark and self.application_color != 'dark':
            self.application_color = 'dark'
            ctk.set_appearance_mode('dark')
            self.slider.set(1)
            self.app_logger.record_log('The dark theme has been set', 'info')
            
        elif not target_is_dark and self.application_color != 'light':
            self.application_color = 'light'
            ctk.set_appearance_mode('light')
            self.slider.set(0)
            self.app_logger.record_log('The light theme has been set', 'info')
            
    def create_slider_themes(self) -> None:
        self.slider = ctk.CTkSlider(
            self,
            from_=0,
            to=1,
            number_of_steps=1,
            width=30,
            height=20
        )
        self.slider.pack(pady=30)
        
        self.slider.bind("<ButtonRelease-1>", self.change_theme)
    
    def create_theme_label(self) -> None:
        label = ctk.CTkLabel(
            self, 
            text='change the theme to white or black:',
            font=('Arial', 24),
            text_color='gray'
        )
        label.pack(pady=10)
        
    def run_app(self):
        self.create_theme_label()
        self.create_slider_themes()
        self.mainloop()