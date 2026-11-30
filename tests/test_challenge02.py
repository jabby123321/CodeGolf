import importlib
import os
import unittest


class TestChallenge02VowelHunter(unittest.TestCase):
    def test_case_01(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge2('abcdE')
        self.assertIs(type(result), int)
        self.assertEqual(result, 2)

    def test_case_02(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge2('AEIOUaeiou')
        self.assertIs(type(result), int)
        self.assertEqual(result, 10)

    def test_case_03(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge2('rhythm')
        self.assertIs(type(result), int)
        self.assertEqual(result, 0)

    def test_case_04(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge2('')
        self.assertIs(type(result), int)
        self.assertEqual(result, 0)

    def test_case_05(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge2('Computer Science')
        self.assertIs(type(result), int)
        self.assertEqual(result, 6)

    def test_case_06(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge2('123!?')
        self.assertIs(type(result), int)
        self.assertEqual(result, 0)


if __name__ == "__main__":
    unittest.main()
