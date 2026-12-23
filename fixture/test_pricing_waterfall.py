import unittest
from pricing_waterfall import price


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            price(8,[(5,4),(None,2)]),
            26,
        )

    def test_boundary(self):
        with self.assertRaises(ValueError):
            price(-1,[(None,3)])

    def test_regression(self):
        self.assertEqual(
            price(15,[(5,5),(10,3),(None,1)]),
            45,
        )

    def test_interaction(self):
        with self.assertRaises(ValueError):
            price(2,[(5,4),(3,3),(None,2)])

    def test_unseen(self):
        with self.assertRaises(ValueError):
            price(0,[(2,8)])

    def test_negative_rates(self):
        for tiers in ([(None, -3)], [(5, 4), (None, -3)]):
            with self.subTest(tiers=tiers), self.assertRaises(ValueError):
                price(1, tiers)

    def test_zero_rate(self):
        self.assertEqual(price(8, [(5, 0), (None, 2)]), 6)

    def test_invalid_bounds_at_zero_usage(self):
        for bound in (3, 5):
            with self.subTest(bound=bound), self.assertRaises(ValueError):
                price(0, [(5, 4), (bound, 3), (None, 2)])

    def test_invalid_unlimited_tier(self):
        for tiers in ([], [(None, 2), (5, 4)], [(None, 2), (None, 4)]):
            with self.subTest(tiers=tiers), self.assertRaises(ValueError):
                price(0, tiers)

    def test_exact_cumulative_boundary(self):
        self.assertEqual(price(10, [(5, 5), (10, 3), (None, 1)]), 40)
