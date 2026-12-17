import sys
import time
import math
from cli import setup_parser
from calc.equation import solve
import calc.stats as stats  
import calc.series as series
import calc.integration as integration  
from calc.arrays import MIN_VALUE, MAX_VALUE, MAX_COUNT, MAX_SEARCH, заполнить, двоичный_поиск, shuffle
from calc.sorting import METHODS
from calc.selection import statistic

MAX_STATS_VALUE = 10000

def измерить(название, операция, параметры):
    начало = time.perf_counter()
    результат = операция(*параметры)
    время = time.perf_counter() - начало
    sys.stderr.write(f"Время операции {название}: {время:.6f} с\n")
    return результат

def прочитать_массив(путь):
    if путь:
        try:
            with open(путь, "r", encoding="utf-8-sig") as f:
                текст = f.read()
        except FileNotFoundError:
            raise OSError("файл не открывается")
    else:
        строки = []
        sys.stderr.write("Введите элементы массива (пустая строка или EOF для окончания):\n")
        while True:
            try:
                строка = input()
                if not строка.strip():
                    break
                строки.append(строка)
            except EOFError:
                break
        текст = " ".join(строки)
    
    текст = текст.replace(",", " ")
    слова = текст.split()
    values = [int(w) for w in слова]
    
    if not (1 <= len(values) <= MAX_COUNT):
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")
    if any(not (MIN_VALUE <= v <= MAX_VALUE) for v in values):
        raise ValueError(f"элементы массива должны быть в диапазоне {MIN_VALUE}..{MAX_VALUE}")
    return values

def записать_массив(путь, values):
    строка = " ".join(str(x) for x in values) + "\n"
    if путь:
        with open(путь, "w", encoding="utf-8") as f:
            f.write(строка)
        sys.stderr.write(f"Записано элементов: {len(values)} в файл {путь}\n")
    else:
       pass
#      print(строка, end="")

def handle_solve(args):
    coefs = [args.a, args.b, args.c]
    count_given = sum(1 for x in coefs if x is not None)
    
    if count_given == 0:

        try:
            a = int(input("Введите A: "))
            b = int(input("Введите B: "))
            c = int(input("Введите C: "))
        except ValueError:
            raise ValueError("коэффициент не является целым числом")
    elif count_given == 3:
        a, b, c = args.a, args.b, args.c
    else:
        raise ValueError("укажите все три коэффициента либо ни одного")

    kind, d, roots = solve(a, b, c)
    if kind == "линейное":
        print("Уравнение линейное")
    else:
        print("Уравнение квадратное")
        
    if d is not None:
        print(f"Дискриминант: {d}")
        
    if len(roots) == 2:
        print(f"x1 = {roots[0]:.3f}")
        print(f"x2 = {roots[1]:.3f}")
    elif len(roots) == 1:
        print(f"x = {roots[0]:.3f}")
    else:
        print("Действительных корней нет")
    return 0

def handle_stats(args):
    if args.input:
        try:
            with open(args.input, 'r', encoding='utf-8') as f:
                lines = f.readlines()
        except FileNotFoundError:
            raise OSError("файл не открывается")
    else:
        lines = []
        while True:
            try:
                user_str = input()
                if user_str == "":
                    break
                lines.append(user_str)
            except EOFError:
                break
                
    values = []
    for line in lines:
        for token in line.split():
            try:
                val = float(token)
                if not math.isfinite(val):
                    raise ValueError("обнаружено некорректное число (NaN или Infinity)")
                if abs(val) > MAX_STATS_VALUE:
                    raise ValueError(f"число {val} превышает по модулю {MAX_STATS_VALUE}")
                
                values.append(val)
                if len(values) > 20:
                    raise ValueError("последовательность содержит более 20 чисел")
            except ValueError as e:
                if "превышает" in str(e) or "содержит" in str(e) or "NaN" in str(e):
                    raise e
                raise ValueError(f"некорректный элемент ввода: '{token}'")

    if not values:
        raise ValueError("последовательность пуста")

    metrics = [
        ("Количество",     lambda v: len(v),             "d"),
        ("Сумма",          stats.get_sum,                ".3f"),
        ("Ср. арифм.",     stats.get_mean,               ".3f"),
        ("Сумма кв.",      stats.get_sum_sq,             ".3f"),
        ("Ср. кв.",        stats.get_rms,                ".3f"),
        ("Дисперсия",      stats.get_variance,           ".3f"),
        ("СКО",            stats.get_std_dev_n,          ".3f"),
        ("Станд. откл.",   stats.get_std_dev_n1,         ".3f"),
        ("Наименьшее",     stats.get_min,                ".3f"),
        ("Наибольшее",     stats.get_max,                ".3f"),
        ("Положительных",  stats.get_positives,          "d"),
        ("Отрицательных",  stats.get_negatives,          "d")
    ]

    for label, func, fmt in metrics:
        res = func(values)
        if res is None:
            print(f"{label}: НЕ СУЩЕСТВУЕТ")
        else:
            print(f"{label}: {res:{fmt}}")
    return 0

def handle_series(args):
    series_map = {
        "third": series.sum_third,
        "sqplus": series.sum_sqplus
    }
    
    if args.func not in series_map:
        raise ValueError(f"неизвестное имя ряда: '{args.func}'")
        
    if args.terms is not None and (args.terms < 1 or args.terms > 10000):
        raise ValueError("количество слагаемых должно быть в диапазоне от 1 до 10000")
    if args.eps is not None and (args.eps <= 0 or args.eps > 0.0001):
        raise ValueError("точность должна быть строго больше 0 и не превышать 0.0001")

    calc_func = series_map[args.func]
    formula, count, total_sum = calc_func(terms=args.terms, eps=args.eps)
    
    print(f"S = {formula}")
    print(f"Слагаемых: {count}")
    print(f"Сумма ряда: {total_sum:.4f}")
    return 0

def handle_integrate(args):
    if args.steps < 1 or args.steps > 100000:
        raise ValueError("количество шагов должно быть в диапазоне от 1 до 100000")

    formula, result_val = integration.integrate(
        func_name=args.func,
        start=args.start,
        to=args.to,
        steps=args.steps
    )

    print(f"F(x) = {formula}")
    print(f"Значение интеграла: {result_val:.4f}")
    return 0

def handle_fill(args):
    if not (1 <= args.count <= MAX_COUNT):
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")
    if args.min > args.max or args.min < MIN_VALUE or args.max > MAX_VALUE:
        raise ValueError("некорректные границы генерации массива")
    
    массив = измерить("fill", заполнить, [args.count, args.min, args.max, args.seed])
    записать_массив(args.output, массив)
    return 0

def handle_sort(args):
    массив = прочитать_массив(args.input)
    descending = (args.order == "desc")
    
    измерить(f"sort ({args.method})", METHODS[args.method], [массив, descending])
    записать_массив(args.output, массив)
    sys.stderr.write("Массив отсортирован.\n")
    return 0

def handle_search(args):
    if abs(args.value) > MAX_SEARCH:
        raise ValueError(f"модуль искомого числа превышает {MAX_SEARCH}")
        
    массив = прочитать_массив(args.input)
    if any(массив[i] > массив[i + 1] for i in range(len(массив) - 1)):
        raise ValueError("массив не упорядочен по возрастанию")
        
    индекс = двоичный_поиск(массив, args.value)
    if индекс is None:
        print(f"Значение {args.value} не найдено.")
        return 1
    print(f"Значение {args.value} имеет элемент с индексом {индекс + 1}.")
    return 0

def handle_select(args):
    массив = прочитать_массив(args.input)
    значение = измерить("select", statistic, [массив, args.rank, args.seed])
    print(f"Значение порядковой статистики: {значение}")
    return 0

def handle_shuffle(args):
    массив = прочитать_массив(args.input)
    измерить("shuffle", shuffle, [массив, args.seed])
    записать_массив(args.output, массив)
    sys.stderr.write("Массив перемешан.\n")
    return 0

def main(argv):
    parser = setup_parser()
    args = parser.parse_args(argv)
    
    if args.command is None:
        parser.print_help()
        return 0
        
    try:
        if args.command == "solve":
            return handle_solve(args)
        elif args.command == "stats":
            return handle_stats(args)
        elif args.command == "series":
            return handle_series(args)
        elif args.command == "integrate":
            return handle_integrate(args)
        elif args.command == "fill":
            return handle_fill(args)
        elif args.command == "sort":
            return handle_sort(args)
        elif args.command == "search":
            return handle_search(args)
        elif args.command == "select":
            return handle_select(args)
        elif args.command == "shuffle":
            return handle_shuffle(args)
#        elif args.command == "quick":
#            args.method = "quick"
#            return handle_sort(args)
#       elif args.command == "merge":
#           args.method = "merge"
#            return handle_sort(args)
        
            
    except (ValueError, OSError) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
