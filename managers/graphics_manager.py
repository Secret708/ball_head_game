from config.config import PATHS, SystemGameCustomization, PopColor, DataGraphicPop
from utils.utils import CreateGameLogger

import matplotlib.pyplot as plt
from pathlib import Path
import numpy as np
import logging

logging.getLogger('matplotlib').setLevel(logging.WARNING)

class GraphicsCreator():
    """
        A class for creating graphs using a wide variety of data
    """
    def __init__(self):
        """
        Initializes the GraphicsCreator by setting up paths, configurations, and constants
        used for saving various types of game analytics visualizations
        """
        self.logger = CreateGameLogger()
        self.paths_parser = PATHS()
        self.game_cutomization_parser = SystemGameCustomization()
        
        self.GAME_GRAPHICS_DIR = Path(self.paths_parser.PATH_TO_FOLDER_FOR_STORING_GRAPHICS)
        self.PATH_MODE = self.paths_parser.PATH_MODE
        self.PATH_TO_SAVE_POP_GRAPHIC = self.paths_parser.PATH_TO_SAVE_POP_GRAPHIC
        self.PATH_TO_SAVE_LEVEL_GRAPHIC = self.paths_parser.PATH_TO_SAVE_LEVEL_GRAPHIC
        self.PATH_TO_SAVE_COLUMNAR_BALLS_GRAPHIC = self.paths_parser.PATH_TO_SAVE_COLUMNAR_BALLS_GRAPHIC
        self.PATH_TO_SAVE_SPECIAL_COLUMNAR_BALLS_GRAPHIC = self.paths_parser.PATH_TO_SAVE_SPECIAL_COLUMNAR_BALLS_GRAPHIC
        self.PATH_TO_SAVE_HEATMAP = self.paths_parser.PATH_TO_SAVE_HEATMAP
        self.PATH_TO_SAVE_COLUNMAR_COLOR_SCORES_GRAPHIC = self.paths_parser.PATH_TO_SAVE_COLUNMAR_COLOR_SCORES_GRAPHIC
        self.PATH_TO_SAVE_POP_INTERVALS = self.paths_parser.PATH_TO_SAVE_POP_INTERVALS
        self.PATH_TO_SAVE_COMBO_HISTORY = self.paths_parser.PATH_TO_SAVE_COMBO_HISTORY
        
        self.pop_graphic_path = str(self.GAME_GRAPHICS_DIR / self.PATH_MODE / self.PATH_TO_SAVE_POP_GRAPHIC)
        self.level_graphic_path = str(self.GAME_GRAPHICS_DIR / self.PATH_MODE / self.PATH_TO_SAVE_LEVEL_GRAPHIC)
        self.columnar_balls_path = str(self.GAME_GRAPHICS_DIR / self.PATH_MODE / self.PATH_TO_SAVE_COLUMNAR_BALLS_GRAPHIC)
        self.special_columnar_balls_path = str(self.GAME_GRAPHICS_DIR / self.PATH_MODE / self.PATH_TO_SAVE_SPECIAL_COLUMNAR_BALLS_GRAPHIC)
        self.heatmap_graphic_path = str(self.GAME_GRAPHICS_DIR / self.PATH_MODE / self.PATH_TO_SAVE_HEATMAP)
        self.columnar_scores_path = str(self.GAME_GRAPHICS_DIR / self.PATH_MODE / self.PATH_TO_SAVE_COLUNMAR_COLOR_SCORES_GRAPHIC)
        self.pop_intervals_path = str(self.GAME_GRAPHICS_DIR / self.PATH_MODE / self.PATH_TO_SAVE_POP_INTERVALS)
        self.combo_history_path = str(self.GAME_GRAPHICS_DIR / self.PATH_MODE / self.PATH_TO_SAVE_COMBO_HISTORY)
        
        self.FIGSIZE = (10, 6)
        self.ALPHA = 0.7
        self.LINESTYLE = '--'
        self.FRAME_WIDTH = self.game_cutomization_parser.FRAME_WIDTH
        self.FRAME_HEIGHT = self.game_cutomization_parser.FRAME_HEIGHT
        
    def heatmap_graphic(self, popped_colors: list[PopColor]) -> None:
        """Creates a heatmap based on the locations of popped balls
        
        Args:
            popped_colors (list[PopColor]): A list of dictionaries, each representing a popped ball.
            Each dictionary contains:
                - 'ball_color' (str): color of the ball
                - 'points_per_ball' (int): points earned for the ball
                - 'timestamp' (int | float): time of popping
                - 'ball_x', 'ball_y' (int): coordinates of the ball on the screen
                - 'combo' (int): combo count at the moment of pop
        Returns:
            None: A heatmap made with matplotlib is saved in a folder 
        """
        if len(popped_colors) < 2:
            self.logger.record_log(message="Not enough data for heatmap", log_type='warning')
            return None
 
        x_coords = [d['ball_x'] for d in popped_colors]
        y_coords = [d['ball_y'] for d in popped_colors]

        plt.figure(figsize=self.FIGSIZE)
        plt.hist2d(
            x_coords, 
            y_coords, 
            bins=(50, 30),
            range=[[0, self.FRAME_WIDTH], [0, self.FRAME_HEIGHT]],
            cmap='hot' 
        )
        plt.colorbar(label='Number of pops')
        plt.title('Heatmap of balloon pops', fontsize=14)
        plt.xlabel('X position (pixels)')
        plt.ylabel('Y position (pixels)')
        plt.gca().invert_yaxis()
        plt.tight_layout()
        plt.savefig(self.heatmap_graphic_path)
        plt.close()
            
        self.logger.record_log(message=f"Heatmap saved: {self.heatmap_graphic_path}", log_type='info')
        return None
    
    def pop_graphic(self, data_graphic_pop: list[DataGraphicPop]) -> None:
        """Сreates a graph of the number of points versus time.

        Args:
            data_graphic_pop (list[DataGraphicPop]): A list of dictionaries, each of them represents statistics for a level
            Each dictionary contains:
                - 'timestamp' (int | float): level update time
                - 'total_score' (int | float): total score per level
                - 'level' (int): current level

        Returns:
            None: The graph is saved to a folder
        """
        if len(data_graphic_pop) < 2:
            self.logger.record_log(message="Not enough data for the graph", log_type='warning')
            return None

        timestamps = []
        scores = []
        for data in data_graphic_pop:
            timestamp = data['timestamp']
            score = data['total_score']
            timestamps.append(timestamp)
            scores.append(score)
            
        plt.figure(figsize=self.FIGSIZE)
        plt.plot(timestamps, scores, marker='o', linestyle='-', color='blue', markersize=5)
        plt.title('Account growth over time', fontsize=16)
        plt.xlabel('Time (seconds)', fontsize=12)
        plt.ylabel('Total_score', fontsize=12)
        plt.grid(True, linestyle=self.LINESTYLE, alpha=self.ALPHA)
        plt.tight_layout()
        plt.savefig(self.pop_graphic_path)
        plt.close()
        
        self.logger.record_log(message=f'The progress chart for total_score has been saved: {self.pop_graphic_path}', log_type='info')
        return None
    
    def level_graphic(self, data_graphic_pop: list[DataGraphicPop]) -> None:
        """Сreates a graphic of the level's growth over time

        Args:
            data_graphic_pop (list[DataGraphicPop]): A list of dictionaries, each of them represents statistics for a level
            Each dictionary contains:
                - 'timestamp' (int | float): level update time
                - 'total_score' (int | float): total score per level
                - 'level' (int): current level

        Returns:
            None: The graph is saved to a folder
        """
        if len(data_graphic_pop) < 2:
            self.logger.record_log(message="Not enough data for the graph", log_type='warning')
            return None
            
        timestamps = []
        levels = []
        for data in data_graphic_pop:
            timestamp = data['timestamp']
            level = data['level']
            timestamps.append(timestamp)
            levels.append(level)
            
        plt.figure(figsize=self.FIGSIZE)
        plt.plot(timestamps, levels, marker='o', linestyle='-', color='purple', markersize=5)
        plt.title('Level progression over time')
        plt.xlabel('Time (seconds)')
        plt.ylabel('Level')
        plt.grid(True, linestyle=self.LINESTYLE, alpha=self.ALPHA)
        plt.savefig(self.level_graphic_path)
        plt.close()
            
        self.logger.record_log(message=f'The level progress graph has been saved: {self.level_graphic_path}', log_type='info')
        return None
        
    def columnar_balls_graphic(self, popped_colors: list[PopColor]) -> None:
        """Creates a bar chart showing how many regular balloons have been popped

        Args:
            popped_colors (list[PopColor]): A list of dictionaries, each representing a popped ball.
            Each dictionary contains:
                - 'ball_color' (str): color of the ball
                - 'points_per_ball' (int): points earned for the ball
                - 'timestamp' (int | float): time of popping
                - 'ball_x', 'ball_y' (int): coordinates of the ball on the screen
                - 'combo' (int): combo count at the moment of pop

        Returns:
            None: The graph is saved to a folder
        """
        if len(popped_colors) < 2:
            self.logger.record_log(message="Not enough data for the graph", log_type='warning')
            return None
        
        counter_сolors = {
            'red': 0,
            'blue': 0,
            'green': 0,
            'yellow': 0,
            'white': 0, 
            'purple': 0
        }
        dict_cols = tuple(counter_сolors.keys())
        
        for data in popped_colors:
            color = data['ball_color']
            if color in dict_cols:
                counter_сolors[color] += 1
            
        colors = list(counter_сolors.keys())
        counts = list(counter_сolors.values())
        
        bar_colors_display = []
        for color in colors:
            if color == 'white':
                bar_colors_display.append('#AEACAC')
            else:
                bar_colors_display.append(color)
                
        plt.figure(figsize=self.FIGSIZE)
        bars = plt.bar(colors, counts, color=bar_colors_display, edgecolor='black', linewidth=1.2)
        for bar, count in zip(bars, counts):
            plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.1, 
                str(count), ha='center', va='bottom', fontweight='bold', fontsize=11)
        plt.title('Number of burst balls by color', fontsize=14)
        plt.xlabel('Color of the ball', fontsize=12)
        plt.ylabel('Quantity', fontsize=12)
        plt.grid(axis='y', linestyle=self.LINESTYLE, alpha=self.ALPHA)
        plt.tight_layout()
        plt.savefig(self.columnar_balls_path)
        plt.close()
        
        self.logger.record_log(message=f'I create a graph with statistics of the number of balls caught by color: {self.columnar_balls_path}', log_type='info')
        return None
        
    def columnar_special_balls_graphic(self, popped_colors: list[PopColor]) -> None:
        """Creates a bar chart showing how many special balls have been popped

        Args:
            popped_colors (list[PopColor]): A list of dictionaries, each representing a popped ball.
            Each dictionary contains:
                - 'ball_color' (str): color of the ball
                - 'points_per_ball' (int): points earned for the ball
                - 'timestamp' (int | float): time of popping
                - 'ball_x', 'ball_y' (int): coordinates of the ball on the screen
                - 'combo' (int): combo count at the moment of pop

        Returns:
            None: The graph is saved to a folder
        """
        if len(popped_colors) < 2:
            self.logger.record_log(message="Not enough data for the graph", log_type='warning')
            return None
        
        counter_colors = {
            'cyan': 0,
            'pink': 0,
            'black': 0
        }
        
        dict_cols = tuple(counter_colors.keys())
        
        for data in popped_colors:
            color = data['ball_color']
            if color in dict_cols:
                counter_colors[color] += 1
            
        colors = list(counter_colors.keys())
        counts = list(counter_colors.values())
        
        bar_colors_display = []
        for color in colors:
            if color == 'white':
                bar_colors_display.append('#AEACAC')
            else:
                bar_colors_display.append(color)
                
        plt.figure(figsize=self.FIGSIZE)
        bars = plt.bar(colors, counts, color=bar_colors_display, edgecolor='black', linewidth=1.2)
        for bar, count in zip(bars, counts):
            plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.1, 
                str(count), ha='center', va='bottom', fontweight='bold', fontsize=11)
        plt.title('Number of burst balls by color', fontsize=14)
        plt.xlabel('Color of the ball', fontsize=12)
        plt.ylabel('Quantity', fontsize=12)
        plt.grid(axis='y', linestyle=self.LINESTYLE, alpha=self.ALPHA)
        plt.tight_layout()
        plt.savefig(self.special_columnar_balls_path)
        plt.close()
        
        self.logger.record_log(message=f'I create a graph with statistics of the number of special balls caught by color: {self.special_columnar_balls_path}', log_type='info')
        return None
        
    def columnar_color_scores_graphic(self, popped_colors: list[PopColor]) -> None:
        """Creates a bar chart showing how many points each type of ball scored for the 
        player, excluding special balls

        Args:
            popped_colors (list[PopColor]): A list of dictionaries, each representing a popped ball.
            Each dictionary contains:
                - 'ball_color' (str): color of the ball
                - 'points_per_ball' (int): points earned for the ball
                - 'timestamp' (int | float): time of popping
                - 'ball_x', 'ball_y' (int): coordinates of the ball on the screen
                - 'combo' (int): combo count at the moment of pop

        Returns:
            None: The graph is saved to a folder
        """
        if len(popped_colors) < 2:
            self.logger.record_log(message="Not enough data for the graph", log_type='warning')
            return None
                
        counter_scores_ball = {
            'red': 0,
            'blue': 0,
            'green': 0,
            'yellow': 0,
            'white': 0,
            'purple': 0   
        }
        for data in popped_colors:
            color = data['ball_color']
            score = data['points_per_ball']
            if color not in ('pink', 'cyan', 'black'):
                counter_scores_ball[color] += score
                
        colors = list(counter_scores_ball.keys())
        scores = list(counter_scores_ball.values())
            
        bar_colors_display = []
        for color in colors:
            if color == 'white':
                bar_colors_display.append('#AEACAC')
            else:
                bar_colors_display.append(color)
                    
        plt.figure(figsize=self.FIGSIZE)
        bars = plt.bar(colors, scores, color=bar_colors_display, edgecolor='black', linewidth=1.2)
        for bar, score in zip(bars, scores):
            plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.1, 
                str(score), ha='center', va='bottom', fontweight='bold', fontsize=11)
        plt.title('Total points earned by ball color', fontsize=14)
        plt.xlabel('Color of the ball', fontsize=12)
        plt.ylabel('Total points', fontsize=12)
        plt.grid(axis='y', linestyle=self.LINESTYLE, alpha=self.ALPHA)
        plt.tight_layout()
        plt.savefig(self.columnar_scores_path)
        plt.close()
            
        self.logger.record_log(message=f'I create a graph with statistics showing how many points each type of ball scored: {self.columnar_scores_path}', log_type='info')
        return None
        
    def pop_intervals_graphic(self, popped_colors: list[PopColor]) -> None:
        """Creates a bar chart showing the player's reaction
        
        Args:
            popped_colors (list[PopColor]): A list of dictionaries, each representing a popped ball.
            Each dictionary contains:
                - 'ball_color' (str): color of the ball
                - 'points_per_ball' (int): points earned for the ball
                - 'timestamp' (int | float): time of popping
                - 'ball_x', 'ball_y' (int): coordinates of the ball on the screen
                - 'combo' (int): combo count at the moment of pop

        Returns:
            None: The graph is saved to a folder 
        """
        if len(popped_colors) < 2:
            self.logger.record_log(message="Not enough data for the graph", log_type='warning')
            return None

        timestamps = []
        for data in popped_colors:
            timestamps.append(data['timestamp'])

        timestamps = sorted(timestamps)
        intervals = np.diff(timestamps)

        plt.figure(figsize=self.FIGSIZE)
        plt.hist(intervals, bins=range(0, int(max(intervals)) + 2), 
            color='skyblue', edgecolor='black', alpha=self.ALPHA)
        plt.title('Intervals between bursts of balls', fontsize=14)
        plt.xlabel('Interval (seconds)', fontsize=12)
        plt.ylabel('Number of cases', fontsize=12)
        plt.grid(axis='y', linestyle=self.LINESTYLE, alpha=self.ALPHA)
        plt.xticks(range(0, int(max(intervals)) + 2))
        plt.tight_layout()
        plt.savefig(self.pop_intervals_path)
        plt.close()
            
        self.logger.record_log(message=f"The interval schedule is saved: {self.pop_intervals_path}", log_type='info')
        return None
    
    def combo_history_graphic(self, popped_colors: list[PopColor]) -> None:
        """Creates a combo-time graph

        Args:
            popped_colors (list[PopColor]): A list of dictionaries, each representing a popped ball.
            Each dictionary contains:
                - 'ball_color' (str): color of the ball
                - 'points_per_ball' (int): points earned for the ball
                - 'timestamp' (int | float): time of popping
                - 'ball_x', 'ball_y' (int): coordinates of the ball on the screen
                - 'combo' (int): combo count at the moment of pop

        Returns:
            None: The graph is saved to a folder
        """
        if len(popped_colors) < 2:
            self.logger.record_log(message="Not enough data for the graph", log_type='warning')
            return None
        
        timestamps = []
        combo_history = []
        for data in popped_colors:
            timestamp = data['timestamp']
            combo = data['combo']
            timestamps.append(timestamp)
            combo_history.append(combo)
            
        plt.figure(figsize=self.FIGSIZE)
        plt.plot(timestamps, combo_history, marker='o', linestyle='-', color='purple', markersize=5)
        plt.title('Combo progression over time')
        plt.xlabel('Time (seconds)')
        plt.ylabel('Combo')
        plt.grid(True, linestyle=self.LINESTYLE, alpha=self.ALPHA)
        plt.savefig(self.combo_history_path)
        plt.close()
        
        self.logger.record_log(message=f'The combo history is saved to a file: {self.combo_history_path}')
        return None