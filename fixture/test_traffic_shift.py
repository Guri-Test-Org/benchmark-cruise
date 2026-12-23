import unittest
from traffic_shift import alerts


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            alerts([(0,10,1),(1,90,1)],8,10,500),
            [0],
        )

    def test_boundary(self):
        with self.assertRaises(ValueError):
            alerts([(1,1,2)],5,1,500)

    def test_regression(self):
        self.assertEqual(
            alerts([(1,20,10),(6,10,0)],5,10,500),
            [1],
        )

    def test_interaction(self):
        self.assertEqual(
            alerts([(1,10,6),(1,100,0)],3,10,1000),
            [],
        )

    def test_unseen(self):
        with self.assertRaises(ValueError):
            alerts([(1,10,-2)],3,5,10)

    def test_nonadjacent_buckets_at_same_timestamp(self):
        rows = [(1, 10, 6), (2, 10, 0), (1, 100, 0)]
        self.assertEqual(alerts(iter(rows), 3, 10, 1000), [])

    def test_invalid_count_types(self):
        for bad in (float("nan"), float("inf"), float("-inf"), 1.5, True):
            for bucket in ((0, bad, 0), (0, 10, bad)):
                with self.subTest(bucket=bucket):
                    with self.assertRaises(ValueError):
                        alerts([bucket, (100, 10, 10)], 3, 10, 500)

    def test_large_integer_counts(self):
        count = 10**400
        self.assertEqual(alerts([(0, count, count)], 3, 10, 500), [0])
