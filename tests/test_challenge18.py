import importlib
import os
import unittest


class TestChallenge18RockPaperScissors(unittest.TestCase):
    def test_case_01(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge18('rock', 'rock')
        self.assertIs(type(result), int)
        self.assertEqual(result, 0)

    def test_case_02(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge18('rock', 'paper')
        self.assertIs(type(result), int)
        self.assertEqual(result, 2)

    def test_case_03(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge18('rock', 'scissors')
        self.assertIs(type(result), int)
        self.assertEqual(result, 1)

    def test_case_04(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge18('paper', 'rock')
        self.assertIs(type(result), int)
        self.assertEqual(result, 1)

    def test_case_05(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge18('paper', 'paper')
        self.assertIs(type(result), int)
        self.assertEqual(result, 0)

    def test_case_06(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge18('paper', 'scissors')
        self.assertIs(type(result), int)
        self.assertEqual(result, 2)

    def test_case_07(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge18('scissors', 'rock')
        self.assertIs(type(result), int)
        self.assertEqual(result, 2)

    def test_case_08(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge18('scissors', 'paper')
        self.assertIs(type(result), int)
        self.assertEqual(result, 1)

    def test_case_09(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge18('scissors', 'scissors')
        self.assertIs(type(result), int)
        self.assertEqual(result, 0)


if __name__ == "__main__":
    unittest.main()
