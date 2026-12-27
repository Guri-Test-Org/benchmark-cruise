"""Synthetic contracts for averages over a stream of readings."""
import unittest

from calculations import average


class StreamingAverage(unittest.TestCase):
    def test_one_shot_input(self):
        self.assertEqual(average(iter([1, 2, 6])), 3)

    def test_empty_input(self):
        self.assertEqual(average(iter([])), 0)
