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

    def test_one_alert_per_timestamp(self):
        self.assertEqual(
            alerts([(1, 10, 6), (1, 10, 6)], 3, 10, 1000),
            [1],
        )

    def test_invalid_bucket_cannot_be_offset_by_another_bucket(self):
        with self.assertRaises(ValueError):
            alerts([(1, 20, 10), (1, -1, -2)], 3, 5, 10)
