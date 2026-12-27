from collections import defaultdict


def earliest(start, end, duration, capacity, units, bookings):
    if start + duration > end:
        return None

    changes = defaultdict(int, {start: 0, end: 0})
    for begin, stop, booked_units in bookings:
        begin = max(begin, start)
        stop = min(stop, end)
        if begin < stop:
            changes[begin] += booked_units
            changes[stop] -= booked_units

    occupied = 0
    available_since = None
    for boundary, change in sorted(changes.items()):
        # The previous span ends here; bookings starting here affect the next span.
        if available_since is not None and boundary - available_since >= duration:
            return available_since
        occupied += change
        if occupied + units > capacity:
            available_since = None
        elif available_since is None:
            available_since = boundary
    return None
