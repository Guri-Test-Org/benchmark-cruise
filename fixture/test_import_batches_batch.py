import unittest
from import_batches_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [{"tenant": "alpha", "event_id": 1}, {"tenant": "alpha", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_deduplicates_within_requested_tenant(self):
        first = {"tenant": "alpha", "event_id": 1, "payload": "first"}
        second = {"tenant": "alpha", "event_id": 2}
        rows = [
            {"tenant": "beta", "event_id": 1},
            first,
            {"tenant": "alpha", "event_id": 1, "payload": "later"},
            second,
        ]
        self.assertEqual(tenant_batch(rows, "alpha"), [first, second])

    def test_no_matching_tenant_returns_empty_batch(self):
        rows = [{"tenant": "beta", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), [])
