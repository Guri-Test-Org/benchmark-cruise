import unittest
from usage_ledger import reconcile


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            reconcile([('a','m',9,2,6),('a','m',9,1,2),('a','m',9,2,6)]),
            {'a': 6},
        )

    def test_boundary(self):
        with self.assertRaises(ValueError):
            reconcile([('a','m',1,1,4),('a','m',1,1,2)])

    def test_regression(self):
        self.assertEqual(
            reconcile([('a','m',2,1,5),('b','m',2,2,7)]),
            {'a': 5, 'b': 7},
        )

    def test_same_revision_on_different_accounts(self):
        self.assertEqual(
            reconcile([('a','m',2,1,5),('b','m',2,1,7)]),
            {'a': 5, 'b': 7},
        )

    def test_interaction(self):
        self.assertEqual(
            reconcile([('a','m',2,1,5),('a','m',2,2,0)]),
            {'a': 0},
        )

    def test_unseen(self):
        self.assertEqual(
            reconcile([('z','x',1,3,0),('z','x',1,2,99),('q','x',1,3,4)]),
            {'z': 0, 'q': 4},
        )

    def test_event_formats(self):
        from usage_ledger_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
