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

    def test_shared_lifetime_takes_precedence(self):
        self.assertEqual(remaining('max-age=90, s-maxage=5', 4), 1)
        self.assertEqual(remaining('s-maxage=0, max-age=90', 0), 0)

    def test_rejects_malformed_lifetime_even_with_valid_alternative(self):
        for directive, alternative in (('max-age', 's-maxage=90'),
                                       ('s-maxage', 'max-age=90')):
            for value in ('', '+100', '-1', '1_00', '１２'):
                with self.subTest(directive=directive, value=value):
                    self.assertEqual(
                        remaining(f'{directive}={value}, {alternative}', 0), 0,
                    )

    def test_age_cannot_increase_lifetime(self):
        self.assertEqual(remaining('max-age=100', -5), 100)
        self.assertEqual(remaining('public', -5), 0)
        self.assertEqual(remaining('max-age=100', 101), 0)

    def test_event_formats(self):
        from cache_policy_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
