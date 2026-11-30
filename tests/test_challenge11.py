import importlib
import os
import unittest


class TestChallenge11PascalsTriangle(unittest.TestCase):
    def test_case_01(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge11(1)
        self.assertIs(type(result), list)
        self.assertEqual(result, [1])

    def test_case_02(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge11(2)
        self.assertIs(type(result), list)
        self.assertEqual(result, [1, 1])

    def test_case_03(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge11(3)
        self.assertIs(type(result), list)
        self.assertEqual(result, [1, 2, 1])

    def test_case_04(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge11(4)
        self.assertIs(type(result), list)
        self.assertEqual(result, [1, 3, 3, 1])

    def test_case_05(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge11(5)
        self.assertIs(type(result), list)
        self.assertEqual(result, [1, 4, 6, 4, 1])

    def test_case_06(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge11(6)
        self.assertIs(type(result), list)
        self.assertEqual(result, [1, 5, 10, 10, 5, 1])

    def test_case_07(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge11(10)
        self.assertIs(type(result), list)
        self.assertEqual(result, [1, 9, 36, 84, 126, 126, 84, 36, 9, 1])


if __name__ == "__main__":
    unittest.main()
