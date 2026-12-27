from collections import defaultdict


def earliest(start, end, duration, capacity, units, bookings):
    deltas = defaultdict(int, {start: 0, end: 0})
    for begin, stop, booked in bookings:
        begin, stop = max(begin, start), min(stop, end)
        if begin < stop:
            deltas[begin] += booked
            deltas[stop] -= booked

    occupied = 0
    available_since = None
    for at, delta in sorted(deltas.items()):
        # A reservation can end at this event before its capacity change.
        if available_since is not None and available_since + duration <= at:
            return available_since
        occupied += delta
        if occupied + units > capacity:
            available_since = None
        elif available_since is None:
            available_since = at
    return None
