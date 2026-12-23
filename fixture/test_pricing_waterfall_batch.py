import unittest
from pricing_waterfall_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [{"tenant": "alpha", "event_id": 1}, {"tenant": "alpha", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_event_ids_are_deduplicated_within_the_requested_tenant(self):
        rows = [
            {"tenant": "beta", "event_id": 1},
            {"tenant": "alpha", "event_id": 1, "amount": 10},
            {"tenant": "alpha", "event_id": 1, "amount": 20},
            {"tenant": "alpha", "event_id": 2},
        ]
        self.assertEqual(tenant_batch(rows, "alpha"), [rows[1], rows[3]])

    def test_no_matching_tenant_returns_an_empty_batch(self):
        rows = [{"tenant": "beta", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), [])
