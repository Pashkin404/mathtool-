import argparse
from calc.sorting import METHODS

def setup_parser():
    """
    Создает и настраивает разборщик параметров командной строки 
    с поддержкой подкоманд (пункт 2.4).
    """
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description="mathtool — утилита для математических расчетов и обработки массивов.",
        allow_abbrev=False
    )
    
    subparsers = parser.add_subparsers(dest="command")
    
   
    solve_parser = subparsers.add_parser("solve", help="Решение квадратных и линейных уравнений", allow_abbrev=False)
    solve_parser.add_argument("-a", type=int, help="Коэффициент A")
    solve_parser.add_argument("-b", type=int, help="Коэффициент B")
    solve_parser.add_argument("-c", type=int, help="Коэффициент C")
    
    stats_parser = subparsers.add_parser("stats", help="Вычисление показателей последовательности", allow_abbrev=False)
    stats_parser.add_argument("--input", type=str, help="Имя входного файла")
    
    series_parser = subparsers.add_parser("series", help="Вычисление суммы ряда", allow_abbrev=False)
    series_parser.add_argument("--func", type=str, required=True, help="Имя ряда (sqplus, third)")
    series_group = series_parser.add_mutually_exclusive_group(required=True)
    series_group.add_argument("--terms", type=int, help="Количество слагаемых")
    series_group.add_argument("--eps", type=float, help="Точность вычисления")
    
    integrate_parser = subparsers.add_parser("integrate", help="Численное интегрирование функции", allow_abbrev=False)
    integrate_parser.add_argument("--func", type=str, required=True, help="Имя функции (ratio, root)")
    integrate_parser.add_argument("--from", dest="start", type=float, required=True, help="Нижний предел")
    integrate_parser.add_argument("--to", type=float, required=True, help="Верхний предел")
    integrate_parser.add_argument("--steps", type=int, required=True, help="Количество шагов")
    
   
   
    fill_parser = subparsers.add_parser("fill", help="Генерация случайного массива элементов", allow_abbrev=False)
    fill_parser.add_argument("-c", "--count", type=int, required=True, help="Количество элементов от 1 до 1 000 000")
    fill_parser.add_argument("--min", type=int, default=-100, help="Минимальная граница значений (по умолчанию -100)")
    fill_parser.add_argument("--max", type=int, default=100, help="Максимальная граница значений (по умолчанию 100)")
    fill_parser.add_argument("--seed", type=int, help="Начальное значение генератора случайных чисел")
    fill_parser.add_argument("-o", "--output", type=str, help="Имя файла для сохранения созданного массива")

    sort_parser = subparsers.add_parser("sort", help="Сортировка переданного массива", allow_abbrev=False)
    sort_parser.add_argument("-m", "--method", type=str, required=True, choices=list(METHODS.keys()), help="Метод сортировки")
    sort_parser.add_argument("--order", type=str, default="asc", choices=["asc", "desc"], help="Направление сортировки (asc или desc)")
    sort_parser.add_argument("-i", "--input", type=str, help="Имя файла с исходным массивом")
    sort_parser.add_argument("-o", "--output", type=str, help="Имя файла для отсортированного массива")

    search_parser = subparsers.add_parser("search", help="Двоичный поиск элемента в отсортированном массиве", allow_abbrev=False)
    search_parser.add_argument("-v", "--value", type=int, required=True, help="Искомое целое число")
    search_parser.add_argument("-i", "--input", type=str, help="Имя файла с массивом по возрастанию")
    
    return parser
