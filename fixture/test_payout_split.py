import unittest
from payout_split import split


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            split(10,{'a':2,'b':1}),
            {'a': 7, 'b': 3},
        )

    def test_boundary(self):
        with self.assertRaises(ValueError):
            split(9,{'a':0})

    def test_regression(self):
        self.assertEqual(
            split(1,{'z':1,'a':1}),
            {'z': 0, 'a': 1},
        )

    def test_interaction(self):
        self.assertEqual(
            split(2**54+3,{'a':1}),
            {'a': 18014398509481987},
        )

    def test_unseen(self):
        self.assertEqual(
            split(2,{'z':1,'b':1,'a':1}),
            {'z': 0, 'b': 1, 'a': 1},
        )

    def test_event_formats(self):
        from payout_split_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
