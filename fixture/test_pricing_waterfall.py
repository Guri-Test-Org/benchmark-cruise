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

    def test_unused_tiers_are_validated(self):
        for tiers in (
            [(5, 4), (None, -2)],
            [(5, 4), (None, 3), (None, 2)],
            [(5, 4), (5, 3), (None, 2)],
            [(5, 4), (float('inf'), 3), (None, 2)],
        ):
            with self.subTest(tiers=tiers), self.assertRaises(ValueError):
                price(1, tiers)

    def test_event_formats(self):
        from pricing_waterfall_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))

    def test_parquet_remains_supported(self):
        from pricing_waterfall_formats import accepts
        self.assertTrue(accepts(" PARQUET "))
