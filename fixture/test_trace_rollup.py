import unittest
from trace_rollup import durations


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            durations([(1,'start','a'),(2,'start','b'),(6,'end','b'),(8,'end','a')]),
            {'a': 3, 'b': 4},
        )

    def test_boundary(self):
        with self.assertRaises(ValueError):
            durations([(3,'start','x'),(2,'end','x')])

    def test_regression(self):
        with self.assertRaises(ValueError):
            durations([(1,'start','a'),(3,'end','b')])

    def test_interaction(self):
        with self.assertRaises(ValueError):
            durations([(3,'start','x')])

    def test_unseen(self):
        with self.assertRaises(ValueError):
            durations([(1,'end','a')])

    def test_event_formats(self):
        from trace_rollup_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
