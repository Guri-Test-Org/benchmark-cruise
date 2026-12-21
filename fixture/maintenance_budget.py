def _merged_intervals(start, end, intervals):
    merged = []
    for a, b in sorted(intervals):
        left = max(a, start)
        right = min(b, end)
        if left >= right:
            continue
        if merged and left <= merged[-1][1]:
            previous_start, previous_end = merged[-1]
            merged[-1] = (previous_start, max(previous_end, right))
        else:
            merged.append((left, right))
    return merged


def downtime(start, end, outages, maintenance):
    windows = _merged_intervals(start, end, maintenance)
    result = 0
    i = 0
    for left, right in _merged_intervals(start, end, outages):
        result += right - left
        while i < len(windows) and windows[i][0] < right:
            a, b = windows[i]
            result -= max(0, min(b, right) - max(a, left))
            if b > right:
                # This window may also cover a later outage.
                break
            i += 1
    return result
