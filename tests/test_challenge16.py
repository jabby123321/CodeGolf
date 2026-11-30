import importlib
import os
import unittest


class TestChallenge16DigitalRoot(unittest.TestCase):
    def test_case_01(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge16(12)
        self.assertIs(type(result), int)
        self.assertEqual(result, 3)

    def test_case_02(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge16(123)
        self.assertIs(type(result), int)
        self.assertEqual(result, 6)

    def test_case_03(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge16(9877)
        self.assertIs(type(result), int)
        self.assertEqual(result, 4)

    def test_case_04(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge16(0)
        self.assertIs(type(result), int)
        self.assertEqual(result, 0)

    def test_case_05(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge16(5)
        self.assertIs(type(result), int)
        self.assertEqual(result, 5)

    def test_case_06(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge16(9999)
        self.assertIs(type(result), int)
        self.assertEqual(result, 9)

    def test_case_07(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge16(1000)
        self.assertIs(type(result), int)
        self.assertEqual(result, 1)

    def test_case_08(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge16(99)
        self.assertIs(type(result), int)
        self.assertEqual(result, 9)


if __name__ == "__main__":
    unittest.main()
