def earliest(start, end, duration, capacity, units, bookings):
    candidates = {start}
    candidates.update(stop for _, stop, _ in bookings if start <= stop < end)
    for at in sorted(candidates):
        if at + duration > end:
            break
        occupied = sum(n for a, b, n in bookings if a <= at < b)
        if occupied + units <= capacity:
            return at
    return None
