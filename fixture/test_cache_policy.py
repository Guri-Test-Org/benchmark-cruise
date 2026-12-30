import unittest
from cache_policy import remaining


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            remaining('public, max-age=100', 40),
            60,
        )

    def test_boundary(self):
        self.assertEqual(
            remaining('max-age=bad', 0),
            0,
        )

    def test_regression(self):
        self.assertEqual(
            remaining('s-maxage=5, max-age=90', 4),
            1,
        )

    def test_interaction(self):
        self.assertEqual(
            remaining('PRIVATE, max-age=100', 2),
            0,
        )

    def test_unseen(self):
        self.assertEqual(
            remaining('public, S-MaxAge=80, max-age=3', 7),
            73,
        )

    def test_zero_shared_lifetime_overrides_max_age(self):
        for header in ('s-maxage=0, max-age=90', 'max-age=90, s-maxage=0'):
            with self.subTest(header=header):
                self.assertEqual(remaining(header, 0), 0)

    def test_malformed_lifetime_fails_closed_even_with_valid_shared_lifetime(self):
        for value in ('1_000', '+10', '-10', '١٠', ''):
            with self.subTest(value=value):
                self.assertEqual(remaining(f's-maxage=50, max-age={value}', 0), 0)

    def test_age_preserves_whole_seconds_without_extending_freshness(self):
        for age, expected in ((-5, 100), (0.5, 99), (99.5, 0), (101, 0)):
            with self.subTest(age=age):
                actual = remaining('max-age=100', age)
                self.assertIs(type(actual), int)
                self.assertEqual(actual, expected)
