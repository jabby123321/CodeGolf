import importlib
import os
import unittest


class TestChallenge09ROT13(unittest.TestCase):
    def test_case_01(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge9('aBc DeF!')
        self.assertIs(type(result), str)
        self.assertEqual(result, 'nOp QrS!')

    def test_case_02(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge9('Hello World!')
        self.assertIs(type(result), str)
        self.assertEqual(result, 'Uryyb Jbeyq!')

    def test_case_03(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge9('abcdefghijklmnopqrstuvwxyz')
        self.assertIs(type(result), str)
        self.assertEqual(result, 'nopqrstuvwxyzabcdefghijklm')

    def test_case_04(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge9('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
        self.assertIs(type(result), str)
        self.assertEqual(result, 'NOPQRSTUVWXYZABCDEFGHIJKLM')

    def test_case_05(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge9('123!?')
        self.assertIs(type(result), str)
        self.assertEqual(result, '123!?')

    def test_case_06(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge9('')
        self.assertIs(type(result), str)
        self.assertEqual(result, '')

    def test_case_07(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge9('nOp QrS!')
        self.assertIs(type(result), str)
        self.assertEqual(result, 'aBc DeF!')


if __name__ == "__main__":
    unittest.main()
