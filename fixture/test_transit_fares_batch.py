import unittest
from transit_fares_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [{"tenant": "alpha", "event_id": 1}, {"tenant": "alpha", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_deduplication_is_scoped_to_tenant(self):
        rows = [
            {"tenant": "beta", "event_id": 1},
            {"tenant": "alpha", "event_id": 1, "fare": 3},
            {"tenant": "alpha", "event_id": 1, "fare": 5},
            {"tenant": "alpha", "event_id": 2, "fare": 4},
        ]
        self.assertEqual(tenant_batch(rows, "alpha"), [rows[1], rows[3]])

    def test_no_matching_tenant(self):
        rows = [{"tenant": "beta", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), [])
