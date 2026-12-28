import unittest
from alert_hysteresis_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [{"tenant": "alpha", "event_id": 1}, {"tenant": "alpha", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_event_id_shared_across_tenants(self):
        first = {"tenant": "alpha", "event_id": 2, "value": "first"}
        duplicate = {"tenant": "alpha", "event_id": 2, "value": "duplicate"}
        last = {"tenant": "alpha", "event_id": 1}
        rows = [{"tenant": "beta", "event_id": 2}, first, duplicate, last]
        self.assertEqual(tenant_batch(rows, "alpha"), [first, last])

    def test_absent_tenant(self):
        rows = [{"tenant": "beta", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), [])
