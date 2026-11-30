import importlib
import os
import unittest


class TestChallenge01ReverseString(unittest.TestCase):
    def test_case_01(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge1('abc')
        self.assertIs(type(result), str)
        self.assertEqual(result, 'cba')

    def test_case_02(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge1('')
        self.assertIs(type(result), str)
        self.assertEqual(result, '')

    def test_case_03(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge1('a')
        self.assertIs(type(result), str)
        self.assertEqual(result, 'a')

    def test_case_04(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge1('Hello World!')
        self.assertIs(type(result), str)
        self.assertEqual(result, '!dlroW olleH')

    def test_case_05(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge1('123 45')
        self.assertIs(type(result), str)
        self.assertEqual(result, '54 321')

    def test_case_06(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge1('a\nb')
        self.assertIs(type(result), str)
        self.assertEqual(result, 'b\na')


if __name__ == "__main__":
    unittest.main()
