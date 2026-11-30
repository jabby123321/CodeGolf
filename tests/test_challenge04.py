import importlib
import os
import unittest


class TestChallenge04FizzBuzz(unittest.TestCase):
    def test_case_01(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge4(0)
        self.assertIs(type(result), str)
        self.assertEqual(result, '')

    def test_case_02(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge4(1)
        self.assertIs(type(result), str)
        self.assertEqual(result, '1')

    def test_case_03(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge4(3)
        self.assertIs(type(result), str)
        self.assertEqual(result, '1\n2\nFizz')

    def test_case_04(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge4(5)
        self.assertIs(type(result), str)
        self.assertEqual(result, '1\n2\nFizz\n4\nBuzz')

    def test_case_05(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge4(15)
        self.assertIs(type(result), str)
        self.assertEqual(result, '1\n2\nFizz\n4\nBuzz\nFizz\n7\n8\nFizz\nBuzz\n11\nFizz\n13\n14\nFizzBuzz')

    def test_case_06(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge4(16)
        self.assertIs(type(result), str)
        self.assertEqual(result, '1\n2\nFizz\n4\nBuzz\nFizz\n7\n8\nFizz\nBuzz\n11\nFizz\n13\n14\nFizzBuzz\n16')


if __name__ == "__main__":
    unittest.main()
