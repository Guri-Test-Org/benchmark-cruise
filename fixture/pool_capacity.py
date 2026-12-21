def earliest(start, end, duration, capacity, units, bookings):
    if start + duration > end:
        return None

    occupied = 0
    changes = {end: 0}
    for begin, stop, count in bookings:
        if begin >= stop:
            continue
        if begin <= start < stop:
            occupied += count
        if start < begin < end:
            changes[begin] = changes.get(begin, 0) + count
        if start < stop < end:
            changes[stop] = changes.get(stop, 0) - count

    available_since = start if occupied + units <= capacity else None
    for at in sorted(changes):
        # A reservation can end at this event before its net change applies.
        if available_since is not None and available_since + duration <= at:
            return available_since
        occupied += changes[at]
        if occupied + units > capacity:
            available_since = None
        elif available_since is None:
            available_since = at
    return None
