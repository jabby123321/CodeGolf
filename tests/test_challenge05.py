import importlib
import os
import unittest


class TestChallenge05PalindromeDetector(unittest.TestCase):
    def test_case_01(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge5('racecar')
        self.assertIs(type(result), bool)
        self.assertEqual(result, True)

    def test_case_02(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge5('YorkStJohn')
        self.assertIs(type(result), bool)
        self.assertEqual(result, False)

    def test_case_03(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge5('Hannah')
        self.assertIs(type(result), bool)
        self.assertEqual(result, True)

    def test_case_04(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge5('a')
        self.assertIs(type(result), bool)
        self.assertEqual(result, True)

    def test_case_05(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge5('ab')
        self.assertIs(type(result), bool)
        self.assertEqual(result, False)

    def test_case_06(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge5('Aa')
        self.assertIs(type(result), bool)
        self.assertEqual(result, True)

    def test_case_07(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge5('abca')
        self.assertIs(type(result), bool)
        self.assertEqual(result, False)

    def test_case_08(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge5('Level')
        self.assertIs(type(result), bool)
        self.assertEqual(result, True)


if __name__ == "__main__":
    unittest.main()
