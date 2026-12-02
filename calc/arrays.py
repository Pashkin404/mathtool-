import random

MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1_000_000
MAX_SEARCH = 1000

def заполнить(count, low, high, seed=None):
    if seed is not None:
        random.seed(seed)
    return [random.randint(low, high) for _ in range(count)]

def двоичный_поиск(массив, target):
    левая = 0
    правая = len(массив) - 1
    while левая <= правая:
        середина = (левая + правая) // 2
        if массив[середина] == target:
            return середина
        if массив[середина] < target:
            левая = середина + 1
        else:
            правая = середина - 1
    return None

def shuffle(values, seed=None):
    rng = random.Random(seed)
    for i in range(len(values) - 1, 0, -1):
        j = rng.randint(0, i)
        values[i], values[j] = values[j], values[i]
