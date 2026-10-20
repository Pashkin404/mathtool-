from calc.arrays import MIN_VALUE, MAX_VALUE

def не_по_порядку(a, b, descending):
    """Определяет логику сравнения элементов (пункт 2.4)."""
    return a < b if descending else a > b

def bubble(массив, descending=False):
    """Сортировка пузырьком (пункт 2.5)."""
    n = len(массив)
    for i in range(n - 1):
        были_обмены = False
        for j in range(n - 1 - i):
            if не_по_порядку(массив[j], массив[j + 1], descending):
                массив[j], массив[j + 1] = массив[j + 1], массив[j]
                были_обмены = True
        if not были_обмены:
            break

def selection(массив, descending=False):
    """Сортировка выбором (пункт 2.6)."""
    n = len(массив)
    for i in range(n - 1):
        лучший = i
        for j in range(i + 1, n):
            if не_по_порядку(массив[лучший], массив[j], descending):
                лучший = j
        массив[i], массив[лучший] = массив[лучший], массив[i]

def insertion(массив, descending=False):
    """Сортировка вставками (пункт 2.7)."""
    n = len(массив)
    for i in range(1, n):
        текущий = массив[i]
        j = i
        while j > 0 and не_по_порядку(массив[j - 1], текущий, descending):
            массив[j] = массив[j - 1]
            j -= 1
        массив[j] = текущий

def counting(массив, descending=False):
    """Сортировка подсчётом (пункт 2.8)."""
    счётчики = [0] * (MAX_VALUE - MIN_VALUE + 1)
    for значение in массив:
        счётчики[значение - MIN_VALUE] += 1
    
    k = 0
    номера = list(range(len(счётчики)))
    if descending:
        номера.reverse()
        
    for номер in номера:
        for _ in range(счётчики[номер]):
            массив[k] = номер + MIN_VALUE
            k += 1

# Полная таблица доступных методов (пункт 2.1, 2.5)
METHODS = {
    "bubble": bubble,
    "selection": selection,
    "insertion": insertion,
    "counting": counting
}
