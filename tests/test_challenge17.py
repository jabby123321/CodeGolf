import importlib
import os
import unittest


class TestChallenge17RangeFinder(unittest.TestCase):
    def test_case_01(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge17([1, 3, 5])
        self.assertIs(type(result), int)
        self.assertEqual(result, 4)

    def test_case_02(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge17([2, -3, 11])
        self.assertIs(type(result), int)
        self.assertEqual(result, 14)

    def test_case_03(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge17([5])
        self.assertIs(type(result), int)
        self.assertEqual(result, 0)

    def test_case_04(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge17([3, 3, 3])
        self.assertIs(type(result), int)
        self.assertEqual(result, 0)

    def test_case_05(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge17([-8, -2, -5])
        self.assertIs(type(result), int)
        self.assertEqual(result, 6)

    def test_case_06(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge17([10, 1])
        self.assertIs(type(result), int)
        self.assertEqual(result, 9)

    def test_case_07(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge17([0, -1, 1])
        self.assertIs(type(result), int)
        self.assertEqual(result, 2)


if __name__ == "__main__":
    unittest.main()
