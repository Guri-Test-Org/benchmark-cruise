import unittest
from retention_buckets import retained


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            retained([(1,1,False),(2,5,False),(3,86400,False)],1),
            [3],
        )

    def test_boundary(self):
        self.assertEqual(
            retained([(1,1,True),(2,3,False)],0),
            [1],
        )

    def test_regression(self):
        self.assertEqual(
            retained([(1,1,False),(2,2,True)],1),
            [1, 2],
        )

    def test_interaction(self):
        self.assertEqual(
            retained([(2,10,False),(5,10,False)],1),
            [5],
        )

    def test_unseen(self):
        self.assertEqual(
            retained([(6,86400,True),(5,0,False),(8,0,False)],1),
            [6, 8],
        )

    def test_event_formats(self):
        from retention_buckets_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
