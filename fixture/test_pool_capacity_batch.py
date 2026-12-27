import unittest
from pool_capacity_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [{"tenant": "alpha", "event_id": 1}, {"tenant": "alpha", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_other_tenant_cannot_claim_event_id(self):
        other = {"tenant": "beta", "event_id": 1}
        first = {"tenant": "alpha", "event_id": 1, "value": "first"}
        repeated = {**first, "value": "repeated"}
        self.assertEqual(tenant_batch([other, first, repeated], "alpha"), [first])

    def test_no_matching_tenant(self):
        rows = [{"tenant": "beta", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), [])
