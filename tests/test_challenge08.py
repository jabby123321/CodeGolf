import importlib
import os
import unittest


class TestChallenge08Fibonacci(unittest.TestCase):
    def test_case_01(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge8(0)
        self.assertIs(type(result), list)
        self.assertEqual(result, [])

    def test_case_02(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge8(1)
        self.assertIs(type(result), list)
        self.assertEqual(result, [0])

    def test_case_03(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge8(2)
        self.assertIs(type(result), list)
        self.assertEqual(result, [0, 1])

    def test_case_04(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge8(3)
        self.assertIs(type(result), list)
        self.assertEqual(result, [0, 1, 1])

    def test_case_05(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge8(4)
        self.assertIs(type(result), list)
        self.assertEqual(result, [0, 1, 1, 2])

    def test_case_06(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge8(10)
        self.assertIs(type(result), list)
        self.assertEqual(result, [0, 1, 1, 2, 3, 5, 8, 13, 21, 34])


if __name__ == "__main__":
    unittest.main()
