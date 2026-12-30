import unittest
from delivery_dedupe import deliver


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            deliver([(2,'a','x'),(4,'a','x')],4),
            [(2, 'a', 'x')],
        )

    def test_boundary(self):
        self.assertEqual(
            deliver([(2,'a','x'),(6,'a','x')],4),
            [(2, 'a', 'x'), (6, 'a', 'x')],
        )

    def test_regression(self):
        self.assertEqual(
            deliver([(2,'a','x'),(5,'b','x')],4),
            [(2, 'a', 'x'), (5, 'b', 'x')],
        )

    def test_interaction(self):
        self.assertEqual(
            deliver([(2,'a','x'),(4,'a','x'),(6,'a','x')],4),
            [(2, 'a', 'x'), (6, 'a', 'x')],
        )

    def test_unseen(self):
        with self.assertRaises(ValueError):
            deliver([(5,'a','x'),(3,'a','y')],3)

    def test_event_formats(self):
        from delivery_dedupe_formats import accepts
        for fmt in ("json", "csv", " NDJSON ", " Parquet "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
