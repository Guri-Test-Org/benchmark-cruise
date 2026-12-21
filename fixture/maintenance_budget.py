def _merge_intervals(intervals):
    merged = []
    for left, right in sorted(intervals):
        if left >= right:
            continue
        if merged and left <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], right))
        else:
            merged.append((left, right))
    return merged


def downtime(start, end, outages, maintenance):
    outages = _merge_intervals((max(a, start), min(b, end)) for a, b in outages)
    maintenance = iter(_merge_intervals(maintenance))
    window = next(maintenance, None)
    result = 0
    for left, right in outages:
        result += right - left
        while window is not None and window[0] < right:
            c, d = window
            result -= max(0, min(d, right) - max(c, left))
            if d > right:
                # This window may also cover part of the next outage.
                break
            window = next(maintenance, None)
    return result
