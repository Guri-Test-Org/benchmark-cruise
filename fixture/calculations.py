"""Synthetic arithmetic functions for the public Auto-fix verification fixture."""
from itertools import chain
from statistics import mean


def clamp(value, lower, upper):
    """Clamp to inclusive bounds; reversed bounds are invalid."""
    if lower > upper:
        raise ValueError("lower must not exceed upper")
    return max(lower, min(value, upper))


def average(values):
    """Return the arithmetic mean, with zero for an empty iterable."""
    readings = iter(values)
    try:
        first = next(readings)
    except StopIteration:
        return 0
    return mean(chain((first,), readings))
