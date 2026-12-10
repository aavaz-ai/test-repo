import unittest


class IntegerSumTest(unittest.TestCase):
    def test_positive_integers(self):
        self.assertEqual(sum([2, 3]), 5)

    def test_empty_input(self):
        self.assertEqual(sum([]), 0)
