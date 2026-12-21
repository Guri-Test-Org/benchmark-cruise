import unittest
from job_leases import active


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            active([(1,'claim','x','a',5),(2,'claim','x','b',9)],3),
            {'x': ('a', 6)},
        )

    def test_boundary(self):
        self.assertEqual(
            active([(1,'claim','x','a',5)],6),
            {},
        )

    def test_regression(self):
        self.assertEqual(
            active([(1,'claim','x','a',5),(6,'claim','x','b',5),(7,'release','x','a',0)],8),
            {'x': ('b', 11)},
        )

    def test_interaction(self):
        self.assertEqual(
            active([(1,'claim','x','a',3),(5,'renew','x','a',5)],6),
            {},
        )

    def test_unseen(self):
        self.assertEqual(
            active([(1,'claim','x','a',5),(6,'renew','x','a',5)],6),
            {},
        )

    def test_live_owner_can_renew_and_release(self):
        events = [(1, 'claim', 'x', 'a', 5), (5, 'renew', 'x', 'a', 5)]
        self.assertEqual(active(events, 6), {'x': ('a', 10)})
        self.assertEqual(active(events + [(7, 'release', 'x', 'a', 0)], 8), {})
