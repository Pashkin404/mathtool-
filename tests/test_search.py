import unittest
from calc.arrays import двоичный_поиск

class SearchTests(unittest.TestCase):
    def test_found(self):
        values = [-10, -5, 0, 12, 35, 80]
        self.assertEqual(двоичный_поиск(values, -10), 0)
        self.assertEqual(двоичный_поиск(values, 35), 4)
        self.assertEqual(двоичный_поиск(values, 80), 5)

    def test_duplicates(self):
        values = [1, 2, 2, 2, 5]
        idx = двоичный_поиск(values, 2)
        self.assertIsNotNone(idx)
        self.assertEqual(values[idx], 2)

    def test_not_found(self):
        values = [1, 3, 5, 7]
        self.assertIsNone(двоичный_поиск(values, 4))
        self.assertIsNone(двоичный_поиск(values, -1))
        self.assertIsNone(двоичный_поиск([], 1))
