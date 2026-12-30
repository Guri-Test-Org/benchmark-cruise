import unittest
from retry_queue import schedule


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            schedule([('m',2,5,None,40),('a',0,1,None,10)]),
            [(6, 'a'), (25, 'm')],
        )

    def test_boundary(self):
        self.assertEqual(
            schedule([('x',8,1,None,250)]),
            [],
        )

    def test_regression(self):
        self.assertEqual(
            schedule([('m',1,4,25,40)]),
            [(25, 'm')],
        )

    def test_interaction(self):
        self.assertEqual(
            schedule([('x',0,0,None,5)]),
            [],
        )

    def test_unseen(self):
        self.assertEqual(
            schedule([('x',0,1,None,20),('x',1,2,None,30)]),
            [(6, 'x')],
        )

    def test_event_formats(self):
        from retry_queue_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
