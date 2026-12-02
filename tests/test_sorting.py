import unittest
from calc.sorting import METHODS

class SortingTests(unittest.TestCase):
    def test_all_methods(self):
        cases = [
            [],
            [5],
            [3, 1, 2, 3, -5, 0],
            [1, 2, 3, 4, 5],
            [5, 4, 3, 2, 1],
            [7, 7, 7]
        ]
        for name, sort_func in METHODS.items():
            for descending in (False, True):
                for original in cases:
                    with self.subTest(method=name, desc=descending, data=original):
                        values = original[:]
                        result = sort_func(values, descending=descending)
                        self.assertIsNone(result)
                        self.assertEqual(values, sorted(original, reverse=descending))
