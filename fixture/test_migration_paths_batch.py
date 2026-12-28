import unittest
from migration_paths_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [{"tenant": "alpha", "event_id": 1}, {"tenant": "alpha", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_deduplicates_only_within_requested_tenant(self):
        first = {"tenant": "alpha", "event_id": 1, "value": "first"}
        rows = [
            {"tenant": "beta", "event_id": 1},
            first,
            {"tenant": "alpha", "event_id": 1, "value": "duplicate"},
        ]
        self.assertEqual(tenant_batch(rows, "alpha"), [first])

    def test_returns_empty_when_requested_tenant_is_absent(self):
        rows = [{"tenant": "beta", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), [])
