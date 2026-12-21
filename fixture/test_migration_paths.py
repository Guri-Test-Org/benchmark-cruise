import unittest
from migration_paths import route


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            route([('a','b',1),('b','c',2)],'a','c'),
            ['a', 'b', 'c'],
        )

    def test_boundary(self):
        self.assertEqual(
            route([('a','b',0),('b','a',0)],'a','c'),
            None,
        )

    def test_regression(self):
        self.assertEqual(
            route([('a','c',9),('a','b',1),('b','c',3)],'a','c'),
            ['a', 'b', 'c'],
        )

    def test_interaction(self):
        self.assertEqual(
            route([('a','b',1),('b','c',1),('c','z',2),('a','y',3),('y','z',1)],'a','z'),
            ['a', 'y', 'z'],
        )

    def test_unseen(self):
        self.assertEqual(
            route([('a','z',8),('a','x',1),('x','y',1),('y','z',0)],'a','z'),
            ['a', 'x', 'y', 'z'],
        )

    def test_event_formats(self):
        from migration_paths_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
