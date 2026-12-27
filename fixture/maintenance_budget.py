def _union(intervals):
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
    outages = _union((max(a, start), min(b, end)) for a, b in outages)
    maintenance = _union(maintenance)
    result = sum(right - left for left, right in outages)

    # Subtract the intersection of the two sorted unions.
    i = j = 0
    while i < len(outages) and j < len(maintenance):
        left, right = outages[i]
        a, b = maintenance[j]
        result -= max(0, min(right, b) - max(left, a))
        if right <= b:
            i += 1
        else:
            j += 1
    return result
