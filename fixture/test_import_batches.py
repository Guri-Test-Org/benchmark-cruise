import unittest
from import_batches import pack


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            pack([('a',2),('b',3),('c',4)],6,2),
            [['a', 'b'], ['c']],
        )

    def test_boundary(self):
        with self.assertRaises(ValueError):
            pack([],4,0)

    def test_regression(self):
        self.assertEqual(
            pack([('a',1),('b',3),('c',0)],4,3),
            [['a', 'b', 'c']],
        )

    def test_interaction(self):
        with self.assertRaises(ValueError):
            pack([('a',9)],4,1)

    def test_unseen(self):
        with self.assertRaises(ValueError):
            pack([('x',3),('y',-1)],8,2)

    def test_event_formats(self):
        from import_batches_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
