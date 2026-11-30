import importlib
import os
import unittest


class TestChallenge07DuplicateRemoval(unittest.TestCase):
    def test_case_01(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge7('hello worLd')
        self.assertIs(type(result), str)
        self.assertEqual(result, 'helo wrd')

    def test_case_02(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge7('quIck brown fox')
        self.assertIs(type(result), str)
        self.assertEqual(result, 'quIck brown fx')

    def test_case_03(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge7('AaBbCc')
        self.assertIs(type(result), str)
        self.assertEqual(result, 'ABC')

    def test_case_04(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge7('a a!! A')
        self.assertIs(type(result), str)
        self.assertEqual(result, 'a !! ')

    def test_case_05(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge7('')
        self.assertIs(type(result), str)
        self.assertEqual(result, '')

    def test_case_06(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge7('123!!')
        self.assertIs(type(result), str)
        self.assertEqual(result, '123!!')

    def test_case_07(self):
        solution = importlib.import_module(os.environ.get("CODE_GOLF_MODULE", "solutions"))
        result = solution.challenge7('banana')
        self.assertIs(type(result), str)
        self.assertEqual(result, 'ban')


if __name__ == "__main__":
    unittest.main()
