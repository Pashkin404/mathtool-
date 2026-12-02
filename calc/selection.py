import random

def partition(массив, левая, правая, rng):
    q = rng.randint(левая, правая)
    массив[q], массив[правая] = массив[правая], массив[q]
    опорный = массив[правая]
    i = левая
    for j in range(левая, правая):
        if массив[j] <= опорный:
            массив[i], массив[j] = массив[j], массив[i]
            i += 1
    массив[i], массив[правая] = массив[правая], массив[i]
    return i

def statistic(values, k, seed=None):
    if not values:
        raise ValueError("массив пуст")
    if isinstance(k, bool) or not isinstance(k, int):
        raise ValueError("номер статистики должен быть целым числом")
    if not (1 <= k <= len(values)):
        raise ValueError(f"номер статистики должен быть от 1 до {len(values)}")

    rng = random.Random(seed)
    цель = k - 1
    левая = 0
    правая = len(values) - 1

    while левая < правая:
        p = partition(values, левая, правая, rng)
        if цель == p:
            return values[p]
        if цель < p:
            правая = p - 1
        else:
            левая = p + 1

    return values[левая]
