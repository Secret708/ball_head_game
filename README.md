# 🎮 BALL HEAD GAME

This is an arcade game where you have to pop balloons with your head.

![Gameplay of my game using a Ryan Gosling GIF](media/video.gif)

---

## 📌 Features

- [ ] Popping balloons with face tracking (MediaPipe)
- [ ] 3 game modes: singleplayer, multiplayer and time trial
- [ ] There is a combo system and multipliers
- [ ] Special Balls: Bombs, 2X Multiplier, 3X Multiplier
- [ ] Automatic saving of statistics and records to JSON files
- [ ] Graph generation: heat maps, progress, intervals, etc.
- [ ] Reproducibility via seed and NumPy statefulness

---

## 🖥️ Requirements

- Python 3.10+
- OpenCV
- MediaPipe
- Pygame (for sound only)
- NumPy
- Matplotlib
- screeninfo

> 💡 Full list of dependencies in `requirements.txt` file.

---

## 📌 Features of game modes

- Singleplayer: A single-player game mode where you pop balloons with just your face.
- Multiplayer: Local multiplayer mode where you and your friends can pop balloons together
- Time mode: A game mode in which you need to collect as many points as possible in a certain amount of time.

## ⚙️ Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Secret708/ball_head_game.git
   cd ball_head_game
   ```

2. Create a virtual environment:
    ```bash
    python -m venv venv
    source venv/bin/activate        # Linux/macOS
    venv\Scripts\activate           # Windows
    ```

3. Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

4. Add sound files to the sounds/ folder:
- ballon_boom.mp3
- level_up_sound.mp3
- ballon_bomb_boom.mp3

5. Launch the game:
    ```bash
    python main.py
    ```

## 🎮 Control
The game doesn't require a keyboard or mouse—you control your face!
Look at the ball → it bursts when it hits your face's hitbox.
Avoid the black balls (bombs)—they kill you at level 4+.

## 🛠️ Settings
All settings can be changed in the code via config/config.py:

Ball radius, points per color, difficulty level
Volume, text positions, line thickness
File paths, game modes

> 💡 Game_constants.json is created on first launch—you can edit it manually!

## 📂 Project structure
```
.
├── main.py                 # Точка входа
├── config/                 # Конфигурация (dataclass, TypedDict)
├── managers/               # Менеджеры (звук, графика, JSON, константы)
├── utils/                  # Утилиты (логгеры, валидация, математика)
├── sounds/                 # Звуковые эффекты (добавьте сами!)
├── game_logs/              # Авто-создаётся: статистика, рекорды, логи
├── graphics/               # Авто-создаётся: графики
├── requirements.txt        # Зависимости
├── LICENSE                 # Лицензия MIT
└── README.md
```

## 📈 What's saved?
📊 Graphs: progress, combos, heatmap, intervals (in the graphics folder)
📄 JSON and Pickle: high scores, level statistics, engine status
🔊 Logs: game.log, app.log

All files are saved in the following subfolders: singleplayer_mode/, multiplayer_mode/, time_mode/.

## 📝 License
This project is distributed under the MIT license

## 🙌 Author
Name: BASIC_OFFICIAL
⚡[GitHub](https://github.com/Secret708)
📧 [Telegram](https://t.me/programmingbasicschan)
📺 [TikTok](https://tiktok.com/@code_basics)