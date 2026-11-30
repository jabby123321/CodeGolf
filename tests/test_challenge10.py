import importlib
import os
import unittest


class TestChallenge10PrimeNumbers(unittest.TestCase):
    def test_case_01(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge10(0)
        self.assertIs(type(result), list)
        self.assertEqual(result, [])

    def test_case_02(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge10(1)
        self.assertIs(type(result), list)
        self.assertEqual(result, [])

    def test_case_03(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge10(2)
        self.assertIs(type(result), list)
        self.assertEqual(result, [2])

    def test_case_04(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge10(4)
        self.assertIs(type(result), list)
        self.assertEqual(result, [2, 3])

    def test_case_05(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge10(19)
        self.assertIs(type(result), list)
        self.assertEqual(result, [2, 3, 5, 7, 11, 13, 17, 19])

    def test_case_06(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge10(20)
        self.assertIs(type(result), list)
        self.assertEqual(result, [2, 3, 5, 7, 11, 13, 17, 19])

    def test_case_07(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge10(30)
        self.assertIs(type(result), list)
        self.assertEqual(result, [2, 3, 5, 7, 11, 13, 17, 19, 23, 29])


if __name__ == "__main__":
    unittest.main()
