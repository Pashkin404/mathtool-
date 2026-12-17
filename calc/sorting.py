from calc.arrays import MIN_VALUE, MAX_VALUE

def не_по_порядку(a, b, descending):
    return a < b if descending else a > b

def раньше(a, b, descending):
    return a > b if descending else a < b

def bubble(массив, descending=False):
    n = len(массив)
    for i in range(n - 1):
        были_обмены = False
        for j in range(n - 1 - i):
            if не_по_порядку(массив[j], массив[j + 1], descending):
                массив[j], массив[j + 1] = массив[j + 1], массив[j]
                были_обмены = True
        if not были_обмены:
            break

# def bubble(массив, descending=False):
#    n = len(массив)
#    for i in range(n - 1):
#        for j in range(n - 1 - i):
#            if не_по_порядку(массив[j], массив[j + 1], descending):
#                массив[j], массив[j + 1] = массив[j + 1], массив[j]


def selection(массив, descending=False):
    n = len(массив)
    for i in range(n - 1):
        лучший = i
        for j in range(i + 1, n):
            if не_по_порядку(массив[лучший], массив[j], descending):
                лучший = j
        массив[i], массив[лучший] = массив[лучший], массив[i]

def insertion(массив, descending=False):
    n = len(массив)
    for i in range(1, n):
        текущий = массив[i]
        j = i
        while j > 0 and не_по_порядку(массив[j - 1], текущий, descending):
            массив[j] = массив[j - 1]
            j -= 1
        массив[j] = текущий

def counting(массив, descending=False):
    счётчики = [0]* (MAX_VALUE - MIN_VALUE + 1)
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

def упорядочить_быстро(массив, левая, правая, descending):
    while левая < правая:
        опорный = массив[(левая + правая) // 2]
        i = левая
        j = правая
        while i <= j:
            while раньше(массив[i], опорный, descending):
                i += 1
            while раньше(опорный, массив[j], descending):
                j -= 1
            if i <= j:
                массив[i], массив[j] = массив[j], массив[i]
                i += 1
                j -= 1
        if (j - левая) < (правая - i):
            упорядочить_быстро(массив, левая, j, descending)
            левая = i
        else:
            упорядочить_быстро(массив, i, правая, descending)
            правая = j

def quick(values, descending=False):
    if len(values) > 1:
        упорядочить_быстро(values, 0, len(values) - 1, descending)

def слить(массив, левая, середина, правая, descending):
    результат = []
    i = левая
    j = середина + 1
    while i <= середина and j <= правая:
        if раньше(массив[j], массив[i], descending):
            результат.append(массив[j])
            j += 1
        else:
            результат.append(массив[i])
            i += 1
    результат.extend(массив[i:середина + 1])
    результат.extend(массив[j:правая + 1])
    массив[левая:правая + 1] = результат

def упорядочить_слиянием(массив, левая, правая, descending):
    if левая >= правая:
        return
    середина = (левая + правая) // 2
    упорядочить_слиянием(массив, левая, середина, descending)
    упорядочить_слиянием(массив, середина + 1, правая, descending)
    слить(массив, левая, середина, правая, descending)

def merge(values, descending=False):
    if len(values) > 1:
        упорядочить_слиянием(values, 0, len(values) - 1, descending)

def просеять(массив, i, размер, descending):
    while True:
        выбранный = i
        for c in (2 * i + 1, 2 * i + 2):
            if c < размер and раньше(массив[выбранный], массив[c], descending):
                выбранный = c
        if выбранный == i:
            return
        массив[i], массив[выбранный] = массив[выбранный], массив[i]
        i = выбранный

def heap(values, descending=False):
    n = len(values)
    for i in range(n // 2 - 1, -1, -1):
        просеять(values, i, n, descending)
    for конец in range(n - 1, 0, -1):
        values[0], values[конец] = values[конец], values[0]
        просеять(values, 0, конец, descending)

METHODS = {
    "bubble": bubble,
    "selection": selection,
    "insertion": insertion,
    "counting": counting,
    "quick": quick,
    "merge": merge,
    "heap": heap
}
