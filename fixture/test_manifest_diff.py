import unittest
from manifest_diff import delta


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            delta({'a':('h',2)}, {'b':('h',2)}),
            ([], [], [('b', 'a')]),
        )

    def test_boundary(self):
        self.assertEqual(
            delta({'a':('h',2)}, {'a':('j',3)}),
            (['a'], [], []),
        )

    def test_regression(self):
        self.assertEqual(
            delta({'a':('h',2)}, {'b':('h',3)}),
            (['a'], ['b'], []),
        )

    def test_interaction(self):
        self.assertEqual(
            delta({'a':('h',2),'b':('h',2)}, {'c':('h',2)}),
            (['a', 'b'], ['c'], []),
        )

    def test_unseen(self):
        self.assertEqual(
            delta({'a':('h',2)}, {'a':('x',3),'b':('h',2)}),
            (['a'], ['b'], []),
        )

    def test_event_formats(self):
        from manifest_diff_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
