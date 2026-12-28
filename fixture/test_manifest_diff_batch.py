import unittest
from manifest_diff_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [{"tenant": "alpha", "event_id": 1}, {"tenant": "alpha", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_deduplicates_within_requested_tenant(self):
        rows = [
            {"tenant": "beta", "event_id": 1},
            {"tenant": "alpha", "event_id": 1},
            {"tenant": "alpha", "event_id": 2},
            {"tenant": "alpha", "event_id": 1, "payload": "duplicate"},
        ]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[1:3])

    def test_returns_empty_when_tenant_is_absent(self):
        rows = [{"tenant": "beta", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), [])
