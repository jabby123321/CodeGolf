import importlib
import os
import unittest


class TestChallenge06Staircase(unittest.TestCase):
    def test_case_01(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge6(0)
        self.assertIs(type(result), str)
        self.assertEqual(result, '')

    def test_case_02(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge6(1)
        self.assertIs(type(result), str)
        self.assertEqual(result, '#')

    def test_case_03(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge6(2)
        self.assertIs(type(result), str)
        self.assertEqual(result, ' #\n##')

    def test_case_04(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge6(3)
        self.assertIs(type(result), str)
        self.assertEqual(result, '  #\n ##\n###')

    def test_case_05(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge6(5)
        self.assertIs(type(result), str)
        self.assertEqual(result, '    #\n   ##\n  ###\n ####\n#####')


if __name__ == "__main__":
    unittest.main()
