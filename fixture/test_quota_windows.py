import unittest
from quota_windows import peak


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            peak([('a',1,5,3),('a',3,6,2),('b',0,2,9)]),
            {'a': 5, 'b': 9},
        )

    def test_boundary(self):
        with self.assertRaises(ValueError):
            peak([('a',0,1,-1)])

    def test_regression(self):
        self.assertEqual(
            peak([('a',3,5,2),('a',1,3,4)]),
            {'a': 4},
        )

    def test_interaction(self):
        self.assertEqual(
            peak([('a',4,4,5)]),
            {},
        )

    def test_unseen(self):
        with self.assertRaises(ValueError):
            peak([('x',4,1,2)])

    def test_event_formats(self):
        from quota_windows_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
