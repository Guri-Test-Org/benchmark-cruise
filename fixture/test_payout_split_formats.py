import unittest
from payout_split_formats import accepts


class CodecTest(unittest.TestCase):
    def test_clients(self):
        self.assertTrue(accepts(" NdJSON "))
        self.assertTrue(accepts("CSV"))
        self.assertFalse(accepts("binary"))
