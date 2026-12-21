import unittest
from alert_hysteresis_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [
            {"tenant": "alpha", "event_id": 1, "payload": "first"},
            {"tenant": "alpha", "event_id": 1, "payload": "second"},
        ]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_tenant_filter_preserves_order_with_shared_event_ids(self):
        rows = [
            {"tenant": "beta", "event_id": 2},
            {"tenant": "alpha", "event_id": 2},
            {"tenant": "alpha", "event_id": 1},
        ]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[1:])

    def test_no_matching_tenant_returns_empty_batch(self):
        rows = [{"tenant": "beta", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), [])
