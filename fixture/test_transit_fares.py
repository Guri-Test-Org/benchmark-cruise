import unittest
from transit_fares import fares


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            fares([('a',0,3),('a',20,2),('b',30,3)],7),
            {'a': 3, 'b': 3},
        )

    def test_boundary(self):
        self.assertEqual(
            fares([('a',30,6),('a',90,5)],8),
            {'a': 8},
        )

    def test_regression(self):
        self.assertEqual(
            fares([('a',0,4),('a',45,3),('a',65,4)],10),
            {'a': 8},
        )

    def test_interaction(self):
        self.assertEqual(
            fares([('b',1439,4),('b',1441,5)],7),
            {'b': 9},
        )

    def test_unseen(self):
        self.assertEqual(
            fares([('b',1,9),('b',1442,8)],5),
            {'b': 10},
        )

    def test_event_formats(self):
        from transit_fares_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
