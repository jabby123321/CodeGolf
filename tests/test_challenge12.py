import importlib
import os
import unittest


class TestChallenge12AnagramDetector(unittest.TestCase):
    def test_case_01(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge12('abc', 'acb')
        self.assertIs(type(result), bool)
        self.assertEqual(result, True)

    def test_case_02(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge12('abcd', 'acb')
        self.assertIs(type(result), bool)
        self.assertEqual(result, False)

    def test_case_03(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge12('Dormitory', 'Dirty Room')
        self.assertIs(type(result), bool)
        self.assertEqual(result, True)

    def test_case_04(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge12('a!1', 'A?')
        self.assertIs(type(result), bool)
        self.assertEqual(result, True)

    def test_case_05(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge12('aab', 'abb')
        self.assertIs(type(result), bool)
        self.assertEqual(result, False)

    def test_case_06(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge12('', '')
        self.assertIs(type(result), bool)
        self.assertEqual(result, True)

    def test_case_07(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge12('123!', '?')
        self.assertIs(type(result), bool)
        self.assertEqual(result, True)

    def test_case_08(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge12('Listen', 'Silent')
        self.assertIs(type(result), bool)
        self.assertEqual(result, True)


if __name__ == "__main__":
    unittest.main()
