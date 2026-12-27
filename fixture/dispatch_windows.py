def available(start, end, closures, duration):
    if duration <= 0:
        raise ValueError("duration must be positive")
    gaps = []
    cursor = start
    for left, right in sorted(closures):
        if right <= start or left >= end:
            continue
        left = max(start, left)
        right = min(end, right)
        if left >= right:
            continue
        if left - cursor >= duration:
            gaps.append((cursor, left))
        cursor = max(cursor, right)

    if end - cursor >= duration:
        gaps.append((cursor, end))
    return gaps
