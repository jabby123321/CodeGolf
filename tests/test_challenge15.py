import importlib
import os
import unittest


class TestChallenge15ListRotation(unittest.TestCase):
    def test_case_01(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge15([1, 2, 3, 4], 2)
        self.assertIs(type(result), list)
        self.assertEqual(result, [3, 4, 1, 2])

    def test_case_02(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge15([1, 2, 3, 4], -1)
        self.assertIs(type(result), list)
        self.assertEqual(result, [4, 1, 2, 3])

    def test_case_03(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge15([1, 2, 3, 4], 5)
        self.assertIs(type(result), list)
        self.assertEqual(result, [2, 3, 4, 1])

    def test_case_04(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge15([1, 2, 3], -4)
        self.assertIs(type(result), list)
        self.assertEqual(result, [3, 1, 2])

    def test_case_05(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge15([1, 2, 3], 0)
        self.assertIs(type(result), list)
        self.assertEqual(result, [1, 2, 3])

    def test_case_06(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge15([1, 2, 3], 3)
        self.assertIs(type(result), list)
        self.assertEqual(result, [1, 2, 3])

    def test_case_07(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge15([9], 10)
        self.assertIs(type(result), list)
        self.assertEqual(result, [9])

    def test_case_08(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge15(['a', 'b', 'c'], 1)
        self.assertIs(type(result), list)
        self.assertEqual(result, ['b', 'c', 'a'])

    def test_case_09(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge15([], 5)
        self.assertIs(type(result), list)
        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()
