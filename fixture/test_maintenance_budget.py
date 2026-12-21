import unittest
from maintenance_budget import downtime


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            downtime(0,100,[(-3,8),(96,104)],[(1,4)]),
            9,
        )

    def test_boundary(self):
        self.assertEqual(
            downtime(2,9,[(5,1),(9,11)],[]),
            0,
        )

    def test_regression(self):
        self.assertEqual(
            downtime(0,20,[(1,9),(3,12)],[]),
            11,
        )

    def test_interaction(self):
        self.assertEqual(
            downtime(0,20,[(1,13)],[(2,6),(4,8)]),
            6,
        )

    def test_unseen(self):
        self.assertEqual(
            downtime(0,10**10,[(0,10**10),(2,11)],[(3,7),(4,5)]),
            9999999996,
        )

    def test_event_formats(self):
        from maintenance_budget_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
