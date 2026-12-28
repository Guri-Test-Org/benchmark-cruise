import unittest
from pricing_waterfall_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        first = {"tenant": "alpha", "event_id": 1, "payload": "first"}
        duplicate = {"tenant": "alpha", "event_id": 1, "payload": "later"}
        self.assertEqual(tenant_batch([first, duplicate], "alpha"), [first])

    def test_event_ids_are_scoped_to_tenant(self):
        other = {"tenant": "beta", "event_id": 1}
        first = {"tenant": "alpha", "event_id": 1}
        second = {"tenant": "alpha", "event_id": 2}
        self.assertEqual(tenant_batch([other, first, second], "alpha"), [first, second])

    def test_no_matching_tenant_returns_empty_batch(self):
        self.assertEqual(tenant_batch([{"tenant": "beta", "event_id": 1}], "alpha"), [])
