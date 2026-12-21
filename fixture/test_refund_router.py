import unittest
from refund_router import balances


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            balances({'a':25},[('a',1,10),('a',1,10)]),
            {'a': 15},
        )

    def test_boundary(self):
        with self.assertRaises(ValueError):
            balances({'a':10},[('a',1,8),('a',2,7)])

    def test_regression(self):
        self.assertEqual(
            balances({'a':20,'b':10},[('a',1,3),('b',1,4)]),
            {'a': 17, 'b': 6},
        )

    def test_interaction(self):
        with self.assertRaises(ValueError):
            balances({'a':10},[('a',1,4),('a',1,2)])

    def test_unseen(self):
        with self.assertRaises(ValueError):
            balances({'a':10},[('a',2,-4)])

    def test_event_formats(self):
        from refund_router_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
