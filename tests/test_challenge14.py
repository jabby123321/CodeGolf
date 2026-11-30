import importlib
import os
import unittest


class TestChallenge14AlphabetPosition(unittest.TestCase):
    def test_case_01(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge14('abc')
        self.assertIs(type(result), list)
        self.assertEqual(result, [1, 2, 3])

    def test_case_02(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge14('D0g')
        self.assertIs(type(result), list)
        self.assertEqual(result, [4, 7])

    def test_case_03(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge14('!!!')
        self.assertIs(type(result), list)
        self.assertEqual(result, [])

    def test_case_04(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge14('')
        self.assertIs(type(result), list)
        self.assertEqual(result, [])

    def test_case_05(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge14('Az9!')
        self.assertIs(type(result), list)
        self.assertEqual(result, [1, 26])

    def test_case_06(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge14('YORK')
        self.assertIs(type(result), list)
        self.assertEqual(result, [25, 15, 18, 11])

    def test_case_07(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge14('a a')
        self.assertIs(type(result), list)
        self.assertEqual(result, [1, 1])


if __name__ == "__main__":
    unittest.main()
