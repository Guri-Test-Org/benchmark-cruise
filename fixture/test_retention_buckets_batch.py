import unittest
from retention_buckets_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [{"tenant": "alpha", "event_id": 1}, {"tenant": "alpha", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_preserves_order_and_first_record_within_tenant(self):
        first = {"tenant": "alpha", "event_id": 2, "value": "first"}
        second = {"tenant": "alpha", "event_id": 1}
        rows = [
            {"tenant": "beta", "event_id": 2},
            first,
            second,
            {"tenant": "alpha", "event_id": 2, "value": "later"},
        ]
        self.assertEqual(tenant_batch(rows, "alpha"), [first, second])

    def test_no_matching_tenant_returns_empty_batch(self):
        rows = [{"tenant": "beta", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), [])
