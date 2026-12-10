import unittest
from main import run

class Tests(unittest.TestCase):
    def test_case_00(self):
        self.assertEqual(run('("data engineer" OR Python) AND NOT Java'), {'valid': True, 'terms': 3, 'operators': 3})
    def test_case_01(self):
        self.assertEqual(run('Python'), {'valid': True, 'terms': 1, 'operators': 0})
    def test_case_02(self):
        self.assertEqual(run('NOT (A OR B)'), {'valid': True, 'terms': 2, 'operators': 2})
    def test_case_03(self):
        self.assertEqual(run('C++ AND C#'), {'valid': True, 'terms': 2, 'operators': 1})
    def test_invalid_00(self):
        with self.assertRaises(ValueError):
            run('A B')
    def test_invalid_01(self):
        with self.assertRaises(ValueError):
            run('(A OR B')
    def test_invalid_02(self):
        with self.assertRaises(ValueError):
            run('A AND')
    def test_invalid_03(self):
        with self.assertRaises(ValueError):
            run('A )')
    def test_invalid_04(self):
        with self.assertRaises(ValueError):
            run('"unterminated')
