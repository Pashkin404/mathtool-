import unittest
from calc.arrays import shuffle

class ShuffleTests(unittest.TestCase):
    def test_composition(self):
        original = [2, 2, -1, 5]
        values = original[:]
        result = shuffle(values, seed=1)
        self.assertIsNone(result)
        self.assertEqual(sorted(values), sorted(original))

    def test_edge_cases(self):
        empty = []
        self.assertIsNone(shuffle(empty, seed=1))
        self.assertEqual(empty, [])

        single = [10]
        self.assertIsNone(shuffle(single, seed=1))
        self.assertEqual(single, [10])

        identical = [4, 4, 4]
        self.assertIsNone(shuffle(identical, seed=1))
        self.assertEqual(identical, [4, 4, 4])

    def test_reproducibility(self):
        original = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        first = original[:]
        second = original[:]
        shuffle(first, seed=42)
        shuffle(second, seed=42)
        self.assertEqual(first, second)
