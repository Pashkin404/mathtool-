import argparse
from calc.sorting import METHODS

def setup_parser():
    parser = argparse.ArgumentParser(prog="mathtest.py")
    subparsers = parser.add_subparsers(dest="command")

    p_solve = subparsers.add_parser("solve")
    p_solve.add_argument("a", nargs="?", type=int)
    p_solve.add_argument("b", nargs="?", type=int)
    p_solve.add_argument("c", nargs="?", type=int)

    p_stats = subparsers.add_parser("stats")
    p_stats.add_argument("-i", "--input")

    p_series = subparsers.add_parser("series")
    p_series.add_argument("--func", required=True)
    group_series = p_series.add_mutually_exclusive_group(required=True)
    group_series.add_argument("--terms", type=int)
    group_series.add_argument("--eps", type=float)

    p_int = subparsers.add_parser("integrate")
    p_int.add_argument("--func", required=True)
    p_int.add_argument("--from", dest="start", type=float, required=True)
    p_int.add_argument("--to", type=float, required=True)
    p_int.add_argument("--steps", type=int, required=True)

    p_fill = subparsers.add_parser("fill")
    p_fill.add_argument("-c", "--count", type=int, required=True)
    p_fill.add_argument("--min", type=int, default=-100)
    p_fill.add_argument("--max", type=int, default=100)
    p_fill.add_argument("--seed", type=int, default=None)
    p_fill.add_argument("-o", "--output", default=None)

    p_sort = subparsers.add_parser("sort")
    p_sort.add_argument("-m", "--method", choices=list(METHODS.keys()), required=True)
    p_sort.add_argument("--order", choices=["asc", "desc"], default="asc")
    p_sort.add_argument("-i", "--input", default=None)
    p_sort.add_argument("-o", "--output", default=None)

    p_search = subparsers.add_parser("search")
    p_search.add_argument("-v", "--value", type=int, required=True)
    p_search.add_argument("-i", "--input", default=None)

    p_select = subparsers.add_parser("select")
    p_select.add_argument("-k", "--rank", type=int, required=True)
    p_select.add_argument("-i", "--input", default=None)
    p_select.add_argument("--seed", type=int, default=None)

    p_shuffle = subparsers.add_parser("shuffle")
    p_shuffle.add_argument("-i", "--input", default=None)
    p_shuffle.add_argument("--seed", type=int, default=None)
    p_shuffle.add_argument("-o", "--output", default=None)

#     p_quick = subparsers.add_parser('quick')
#     p_quick.add_argument("--order", choices=["asc", "desc"], default="asc")
#     p_quick.add_argument("-i", "--input", default=None)
#     p_quick.add_argument("-o", "--output", default=None)

#    p_merge = subparsers.add_parser('merge')
#    p_merge.add_argument("--order", choices=["asc", "desc"], default="asc") 
#    p_merge.add_argument("-i", "--input", default=None)
#    p_merge.add_argument("-o", "--output", default=None)
  
    return parser
