def _clipped_union(start, end, intervals):
    merged = []
    for left, right in sorted((max(a, start), min(b, end)) for a, b in intervals):
        if left >= right:
            continue
        if merged and left <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], right))
        else:
            merged.append((left, right))
    return merged


def downtime(start, end, outages, maintenance):
    outages = _clipped_union(start, end, outages)
    maintenance = _clipped_union(start, end, maintenance)
    result = sum(right - left for left, right in outages)

    i = j = 0
    while i < len(outages) and j < len(maintenance):
        left, right = outages[i]
        planned_left, planned_right = maintenance[j]
        result -= max(0, min(right, planned_right) - max(left, planned_left))
        if right <= planned_right:
            i += 1
        else:
            j += 1
    return result
