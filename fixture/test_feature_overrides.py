import unittest
from feature_overrides import overlay


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            overlay({'a':{'x':1,'y':2}}, {'a':{'x':None}}),
            {'a': {'y': 2}},
        )

    def test_boundary(self):
        self.assertEqual(
            overlay({'x':[1]}, {'x':[]}),
            {'x': []},
        )

    def test_regression(self):
        self.assertEqual(
            overlay({}, {'a':{'x':None,'v':3}}),
            {'a': {'v': 3}},
        )

    def test_interaction(self):
        self.assertEqual(
            (lambda a: overlay(a,{})['x'] is a['x'])({'x':[1]}),
            False,
        )

    def test_unseen(self):
        self.assertEqual(
            (lambda a: overlay({},a)['z'][0] is a['z'][0])({'z':[{'v':1}]}),
            False,
        )

    def test_event_formats(self):
        from feature_overrides_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
