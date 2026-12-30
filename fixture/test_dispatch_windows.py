import unittest
from dispatch_windows import available


class Contract(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(
            available(9,19,[(14,16),(7,10)],3),
            [(10, 14), (16, 19)],
        )

    def test_boundary(self):
        self.assertEqual(
            available(0,10,[(2,4),(4,12)],3),
            [],
        )

    def test_regression(self):
        self.assertEqual(
            available(0,24,[(2,17),(4,6),(19,21)],2),
            [(0, 2), (17, 19), (21, 24)],
        )

    def test_interaction(self):
        self.assertEqual(
            available(0,12,[(4,4),(8,5)],2),
            [(0, 12)],
        )

    def test_unseen(self):
        self.assertEqual(
            available(3,25,[(1,15),(6,10),(8,7),(18,20)],3),
            [(15, 18), (20, 25)],
        )

    def test_event_formats(self):
        from dispatch_windows_formats import accepts
        for fmt in ("json", "csv", " NDJSON "):
            self.assertTrue(accepts(fmt))
        self.assertFalse(accepts("js"))
