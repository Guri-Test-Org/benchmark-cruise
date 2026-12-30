import unittest
from oncall_escalation import owner


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            owner([('a',1,10,4),('b',2,8,8)],3,set()),
            'b',
        )

    def test_boundary(self):
        self.assertEqual(
            owner([('a',0,12,2)],12,[]),
            None,
        )

    def test_regression(self):
        self.assertEqual(
            owner([('b',22,5,3),('a',1,2,1)],1,[]),
            'b',
        )

    def test_interaction(self):
        self.assertEqual(
            owner([('x',1,10,3),('a',1,10,3)],3,[]),
            'a',
        )

    def test_unseen(self):
        self.assertEqual(
            owner([('x',23,2,8),('b',20,3,1)],23,['x']),
            'b',
        )

    def test_event_formats(self):
        from oncall_escalation_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
