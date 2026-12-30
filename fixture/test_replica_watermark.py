import unittest
from replica_watermark import watermark


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            watermark({'a':2},[('a',3),('a',3),('a',5)]),
            {'a': 3},
        )

    def test_boundary(self):
        self.assertEqual(
            watermark({'a':8},[('b',0)]),
            {'a': 8, 'b': 0},
        )

    def test_regression(self):
        self.assertEqual(
            watermark({'a':1},[('a',3),('a',2)]),
            {'a': 3},
        )

    def test_interaction(self):
        self.assertEqual(
            watermark({},[('z',3)]),
            {'z': -1},
        )

    def test_unseen(self):
        self.assertEqual(
            watermark({},[('z',2),('a',1),('z',0),('a',0),('z',1)]),
            {'z': 2, 'a': 1},
        )

    def test_event_formats(self):
        from replica_watermark_formats import accepts
        for fmt in ("json", "csv", "parquet", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
