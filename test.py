import librosa

# Загрузка аудио
y, sr = librosa.load("sounds/Кошак обрыган - Манго (4beat.ru).mp3", sr=None)

# Обнаружение битов
tempo, beats = librosa.beat.beat_track(y=y, sr=sr, units='frames')

# Преобразование фреймов в секунды
beat_times = librosa.frames_to_time(beats, sr=sr)

tempo_scalar = tempo.item()  # или tempo[0]
print(f"Темп: {tempo_scalar:.2f} BPM")
print("Метки битов (сек):", beat_times)  # первые 10 битов