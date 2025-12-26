import numpy as np

# Запуск 1
rng1 = np.random.default_rng(seed=123)
color1 = tuple(rng1.choice([(255,0,0), (0,255,0)], p=[0.7, 0.3]).tolist())
print("Run 1:", color1)

# Запуск 2
rng2 = np.random.default_rng(seed=123)
color2 = tuple(rng2.choice([(255,0,0), (0,255,0)], p=[0.7, 0.3]).tolist())
print("Run 2:", color2)