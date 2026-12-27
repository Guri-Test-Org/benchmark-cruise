def earliest(start, end, duration, capacity, units, bookings):
    changes = {start: 0, end: 0}
    for begin, stop, booked in bookings:
        begin, stop = max(start, begin), min(end, stop)
        if begin < stop:
            changes[begin] = changes.get(begin, 0) + booked
            changes[stop] = changes.get(stop, 0) - booked

    boundaries = sorted(changes)
    at = start
    occupied = 0
    for left, right in zip(boundaries, boundaries[1:]):
        occupied += changes[left]
        if occupied + units > capacity:
            # No reservation can cross this segment.
            at = right
        elif at + duration <= right:
            return at
    return None
