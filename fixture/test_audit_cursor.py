import unittest
from audit_cursor import page


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            page([('a',4,3),('b',5,8),('a',4,2)],'a',1),
            ([3], (4, 3)),
        )

    def test_boundary(self):
        with self.assertRaises(ValueError):
            page([],'a',0)

    def test_regression(self):
        self.assertEqual(
            page(iter([('a',5,6),('a',5,4),('a',4,8)]),'a',1,(5,6)),
            ([4], (5, 4)),
        )

    def test_interaction(self):
        self.assertEqual(
            page([('a',3,2),('b',2,4)],'a',1),
            ([2], None),
        )

    def test_unseen(self):
        self.assertEqual(
            page([('t',9,1),('t',8,9),('t',9,7),('t',9,5)],'t',2,(9,6)),
            ([5, 1], (9, 1)),
        )

    def test_event_formats(self):
        from audit_cursor_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
