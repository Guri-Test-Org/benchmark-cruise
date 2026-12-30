import unittest
from alert_hysteresis import transitions


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            transitions([('a',1,True),('b',2,True),('a',3,True)]),
            [('a', 3, True)],
        )

    def test_boundary(self):
        self.assertEqual(
            transitions([('a',0,True),('a',1,True),('a',2,True)]),
            [('a', 1, True)],
        )

    def test_regression(self):
        self.assertEqual(
            transitions([('a',1,True),('a',2,False),('a',3,True)]),
            [],
        )

    def test_interaction(self):
        self.assertEqual(
            transitions([('a',1,True),('a',8,True)]),
            [],
        )

    def test_unseen(self):
        self.assertEqual(
            transitions([('a',1,True),('a',2,True),('a',3,False),('a',11,False),('a',12,False)]),
            [('a', 2, True), ('a', 12, False)],
        )

    def test_five_minute_gap_with_interleaved_services(self):
        self.assertEqual(
            transitions([('a', 1, True), ('b', 2, True), ('a', 6, True),
                         ('b', 8, True), ('b', 9, True)]),
            [('a', 6, True), ('b', 9, True)],
        )

    def test_failure_interrupts_recovery(self):
        self.assertEqual(
            transitions([('a', 1, True), ('a', 2, True), ('a', 3, False),
                         ('a', 4, True), ('a', 5, False), ('a', 6, False)]),
            [('a', 2, True), ('a', 6, False)],
        )

    def test_event_formats(self):
        from alert_hysteresis_formats import accepts
        for fmt in ("json", "csv", " NDJSON ", "parquet"):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
