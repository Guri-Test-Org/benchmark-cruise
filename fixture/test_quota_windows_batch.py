import unittest
from quota_windows_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [{"tenant": "alpha", "event_id": 1}, {"tenant": "alpha", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_deduplicates_within_requested_tenant(self):
        rows = [
            {"tenant": "beta", "event_id": 1},
            {"tenant": "alpha", "event_id": 1, "value": "first"},
            {"tenant": "alpha", "event_id": 1, "value": "second"},
            {"tenant": "alpha", "event_id": 2},
        ]
        self.assertEqual(tenant_batch(rows, "alpha"), [rows[1], rows[3]])

    def test_returns_empty_batch_for_missing_tenant(self):
        rows = [{"tenant": "beta", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), [])
