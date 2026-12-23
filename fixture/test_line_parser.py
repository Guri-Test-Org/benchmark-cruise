import unittest
from line_parser import lines


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            lines([b'a\r',b'\n\nend']),
            ['a', '', 'end'],
        )

    def test_boundary(self):
        with self.assertRaises(UnicodeDecodeError):
            lines([b'\xff'])

    def test_incomplete_final_character(self):
        with self.assertRaises(UnicodeDecodeError):
            lines([b'ok\n\xe2', b'\x82'])

    def test_regression(self):
        self.assertEqual(
            lines([b'\xe2',b'\x82\xac\n']),
            ['€'],
        )

    def test_interaction(self):
        self.assertEqual(
            lines([b'a\r\r\n']),
            ['a\r'],
        )

    def test_unseen(self):
        self.assertEqual(
            lines([b'a\n',b'b\r']),
            ['a', 'b\r'],
        )
