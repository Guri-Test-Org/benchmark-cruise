import unittest
from transit_fares_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [{"tenant": "alpha", "event_id": 1}, {"tenant": "alpha", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_deduplicates_within_requested_tenant(self):
        foreign = {"tenant": "beta", "event_id": 1}
        first = {"tenant": "alpha", "event_id": 1, "fare": 3}
        duplicate = {"tenant": "alpha", "event_id": 1, "fare": 5}
        second = {"tenant": "alpha", "event_id": 2}
        self.assertEqual(
            tenant_batch([foreign, first, duplicate, second], "alpha"),
            [first, second],
        )

    def test_returns_empty_when_no_records_match(self):
        rows = [{"tenant": "beta", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), [])
