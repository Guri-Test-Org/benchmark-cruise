from collections import defaultdict


def peak(reservations):
    events = defaultdict(list)
    for pool, start, end, units in reservations:
        if units < 0:
            raise ValueError("negative load")
        if end < start:
            raise ValueError("interval ends before it starts")
        if start == end:
            continue
        events[pool].append((start, units))
        events[pool].append((end, -units))
    peaks = {}
    for pool, changes in events.items():
        current = high = 0
        # At a shared endpoint, release capacity before allocating it.
        for _, delta in sorted(changes):
            current += delta
            high = max(high, current)
        peaks[pool] = high
    return peaks
