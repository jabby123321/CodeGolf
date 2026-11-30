import importlib
import os
import unittest


class TestChallenge03DigitMaths(unittest.TestCase):
    def test_case_01(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge3(42)
        self.assertIs(type(result), tuple)
        self.assertEqual(result, (6, 8))

    def test_case_02(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge3(105)
        self.assertIs(type(result), tuple)
        self.assertEqual(result, (6, 0))

    def test_case_03(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge3(7)
        self.assertIs(type(result), tuple)
        self.assertEqual(result, (7, 7))

    def test_case_04(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge3(999)
        self.assertIs(type(result), tuple)
        self.assertEqual(result, (27, 729))

    def test_case_05(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge3(12345)
        self.assertIs(type(result), tuple)
        self.assertEqual(result, (15, 120))

    def test_case_06(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge3(1000)
        self.assertIs(type(result), tuple)
        self.assertEqual(result, (1, 0))


if __name__ == "__main__":
    unittest.main()
