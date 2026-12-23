def earliest(start, end, duration, capacity, units, bookings):
    changes = {start: 0, end: 0}
    for begin, stop, count in bookings:
        begin = max(begin, start)
        stop = min(stop, end)
        if begin < stop:
            changes[begin] = changes.get(begin, 0) + count
            changes[stop] = changes.get(stop, 0) - count

    occupied = 0
    available_since = None
    for at in sorted(changes):
        # A reservation ending here is unaffected by changes at this instant.
        if available_since is not None and available_since + duration <= at:
            return available_since
        occupied += changes[at]
        if occupied + units > capacity:
            available_since = None
        elif available_since is None:
            available_since = at
    return None
