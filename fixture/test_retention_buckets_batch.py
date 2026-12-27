import unittest
from retention_buckets_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [{"tenant": "alpha", "event_id": 1}, {"tenant": "alpha", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_deduplicates_only_within_requested_tenant(self):
        rows = [
            {"tenant": "beta", "event_id": 1},
            {"tenant": "alpha", "event_id": 1},
            {"tenant": "alpha", "event_id": 2},
            {"tenant": "alpha", "event_id": 1, "later": True},
        ]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[1:3])

    def test_returns_empty_batch_without_matching_tenant(self):
        rows = [{"tenant": "beta", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), [])
