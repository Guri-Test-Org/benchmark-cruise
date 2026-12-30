import unittest
from inventory_hold import reserve


def rollback(stock, now, amount):
    try:
        reserve(stock, now, amount)
    except ValueError:
        return stock
    raise AssertionError("reservation should fail")


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            reserve([('a',2,8),('b',3,4),('c',4,5)],2,6),
            [('b', 4), ('c', 2)],
        )

    def test_boundary(self):
        with self.assertRaises(ValueError):
            reserve([],2,1)

    def test_regression(self):
        self.assertEqual(
            reserve([('b',8,5),('a',8,2)],5,4),
            [('a', 2), ('b', 2)],
        )

    def test_interaction(self):
        self.assertEqual(
            rollback([('x',9,4),('y',7,3)],5,9),
            [('x', 9, 4), ('y', 7, 3)],
        )

    def test_unseen(self):
        self.assertEqual(
            rollback([('a',4,1),('z',6,5),('b',6,4)],4,10),
            [('a', 4, 1), ('z', 6, 5), ('b', 6, 4)],
        )

    def test_event_formats(self):
        from inventory_hold_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
