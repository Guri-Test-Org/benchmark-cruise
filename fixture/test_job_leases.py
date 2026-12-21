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

    def test_future_events_are_ignored(self):
        events = [
            (1, 'claim', 'x', 'a', 5),
            (2, 'claim', 'y', 'a', 5),
            (3, 'claim', 'z', 'a', 5),
            (4, 'renew', 'x', 'a', 10),
            (4, 'release', 'y', 'a', 0),
            (4, 'claim', 'w', 'a', 5),
        ]
        self.assertEqual(
            active(events, 3),
            {'x': ('a', 6), 'y': ('a', 7), 'z': ('a', 8)},
        )

    def test_live_owner_can_renew_and_release(self):
        events = [
            (1, 'claim', 'x', 'a', 5),
            (2, 'renew', 'x', 'b', 10),
            (3, 'renew', 'x', 'a', 5),
            (7, 'release', 'x', 'a', 0),
        ]
        self.assertEqual(active(events, 2), {'x': ('a', 6)})
        self.assertEqual(active(events, 6), {'x': ('a', 8)})
        self.assertEqual(active(events, 7), {})

    def test_event_formats(self):
        from job_leases_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
