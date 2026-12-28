def earliest(start, end, duration, capacity, units, bookings):
    changes = {start: 0, end: 0}
    for a, b, n in bookings:
        a, b = max(a, start), min(b, end)
        if a < b:
            changes[a] = changes.get(a, 0) + n
            changes[b] = changes.get(b, 0) - n

    occupied = 0
    free_since = None
    for at in sorted(changes):
        if free_since is not None and free_since + duration <= at:
            return free_since
        occupied += changes[at]
        if occupied + units > capacity:
            free_since = None
        elif free_since is None:
            free_since = at
    return None
