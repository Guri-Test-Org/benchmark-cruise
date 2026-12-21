import unittest
from release_plan import waves


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            waves({'web':['api'],'api':[],'bad':['bad']},['web']),
            [['api'], ['web']],
        )

    def test_boundary(self):
        with self.assertRaises(ValueError):
            waves({'a':['b'],'b':['a']},['a'])

    def test_regression(self):
        self.assertEqual(
            waves({'ui':['api','cdn'],'api':['db'],'cdn':['db'],'db':[]},['ui']),
            [['db'], ['api', 'cdn'], ['ui']],
        )

    def test_interaction(self):
        with self.assertRaises(KeyError):
            waves({'api':['db'],'db':['disk']},['api'])

    def test_unseen(self):
        with self.assertRaises(ValueError):
            waves({'w':['a'],'a':['b'],'b':['a']},['w'])

    def test_event_formats(self):
        from release_plan_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
