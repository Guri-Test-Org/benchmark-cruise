import unittest
from transit_fares_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [
            {"tenant": "alpha", "event_id": 1, "fare": 3},
            {"tenant": "alpha", "event_id": 1, "fare": 5},
        ]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_event_ids_are_scoped_to_tenant(self):
        rows = [
            {"tenant": "beta", "event_id": 1},
            {"tenant": "alpha", "event_id": 1},
            {"tenant": "alpha", "event_id": 2},
        ]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[1:])

    def test_no_matching_tenant_returns_empty_batch(self):
        rows = [{"tenant": "beta", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), [])
