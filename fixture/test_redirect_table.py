import unittest
from redirect_table import resolve


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            resolve({'a':'b','b':'c','z':'z'},['a','n']),
            {'a': 'c', 'n': 'n'},
        )

    def test_boundary(self):
        self.assertEqual(
            resolve({str(i):str(i+1) for i in range(2000)},['0']),
            {'0': '2000'},
        )

    def test_regression(self):
        with self.assertRaises(ValueError):
            resolve({'a':'a'},['a'])

    def test_interaction(self):
        with self.assertRaises(ValueError):
            resolve({'a':'b','b':'c','c':'b'},['a'])

    def test_unseen(self):
        with self.assertRaises(ValueError):
            resolve({'x':'y','y':'x'},['n','x'])

    def test_event_formats(self):
        from redirect_table_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
