import unittest
from line_parser_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [{"tenant": "alpha", "event_id": 1}, {"tenant": "alpha", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_event_ids_are_scoped_to_requested_tenant(self):
        first = {"tenant": "alpha", "event_id": 2, "value": "first"}
        second = {"tenant": "alpha", "event_id": 1}
        rows = [
            {"tenant": "beta", "event_id": 2},
            first,
            second,
            {"tenant": "alpha", "event_id": 2, "value": "duplicate"},
        ]
        self.assertEqual(tenant_batch(iter(rows), "alpha"), [first, second])

    def test_missing_tenant_returns_empty_batch(self):
        rows = [{"tenant": "beta", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), [])
