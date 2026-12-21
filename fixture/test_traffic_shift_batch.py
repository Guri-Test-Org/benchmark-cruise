import unittest
from traffic_shift_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [{"tenant": "alpha", "event_id": 1}, {"tenant": "alpha", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_shared_id_does_not_suppress_matching_event(self):
        rows = [
            {"tenant": "beta", "event_id": 1},
            {"tenant": "alpha", "event_id": 1, "payload": "first"},
            {"tenant": "alpha", "event_id": 1, "payload": "later"},
            {"tenant": "alpha", "event_id": 2},
        ]
        self.assertEqual(tenant_batch(rows, "alpha"), [rows[1], rows[3]])

    def test_no_matching_events(self):
        rows = [{"tenant": "beta", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), [])
