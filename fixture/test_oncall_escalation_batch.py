import unittest
from oncall_escalation_batch import tenant_batch


class BatchTest(unittest.TestCase):
    def test_first_occurrence(self):
        rows = [{"tenant": "alpha", "event_id": 1}, {"tenant": "alpha", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), rows[:1])

    def test_deduplication_is_scoped_to_the_requested_tenant(self):
        other = {"tenant": "beta", "event_id": 2}
        first = {"tenant": "alpha", "event_id": 2, "shift": "early"}
        second = {"tenant": "alpha", "event_id": 1}
        duplicate = {"tenant": "alpha", "event_id": 2, "shift": "late"}

        self.assertEqual(
            tenant_batch([other, first, second, duplicate], "alpha"), [first, second]
        )

    def test_no_matches_returns_an_empty_batch(self):
        rows = [{"tenant": "beta", "event_id": 1}]
        self.assertEqual(tenant_batch(rows, "alpha"), [])
