def earliest(start, end, duration, capacity, units, bookings):
    candidates = {start}
    candidates.update(stop for _, stop, _ in bookings if start <= stop < end)
    boundaries = {point for a, b, _ in bookings for point in (a, b)}
    for at in sorted(candidates):
        until = at + duration
        if until > end:
            break
        # Occupancy stays constant between booking boundaries.
        checkpoints = {at}
        checkpoints.update(point for point in boundaries if at < point < until)
        if all(
            sum(n for a, b, n in bookings if a <= point < b) + units <= capacity
            for point in checkpoints
        ):
            return at
    return None
