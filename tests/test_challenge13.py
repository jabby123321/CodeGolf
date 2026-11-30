import importlib
import os
import unittest


class TestChallenge13BinaryOnesCalculator(unittest.TestCase):
    def test_case_01(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge13(0)
        self.assertIs(type(result), int)
        self.assertEqual(result, 0)

    def test_case_02(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge13(1)
        self.assertIs(type(result), int)
        self.assertEqual(result, 1)

    def test_case_03(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge13(2)
        self.assertIs(type(result), int)
        self.assertEqual(result, 1)

    def test_case_04(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge13(7)
        self.assertIs(type(result), int)
        self.assertEqual(result, 3)

    def test_case_05(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge13(42)
        self.assertIs(type(result), int)
        self.assertEqual(result, 3)

    def test_case_06(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge13(255)
        self.assertIs(type(result), int)
        self.assertEqual(result, 8)

    def test_case_07(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge13(256)
        self.assertIs(type(result), int)
        self.assertEqual(result, 1)

    def test_case_08(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge13(1023)
        self.assertIs(type(result), int)
        self.assertEqual(result, 10)


if __name__ == "__main__":
    unittest.main()
