def _merged_intervals(start, end, intervals):
    merged = []
    for left, right in sorted((max(a, start), min(b, end)) for a, b in intervals):
        if left >= right:
            continue
        if merged and left <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(right, merged[-1][1]))
        else:
            merged.append((left, right))
    return merged


def downtime(start, end, outages, maintenance):
    outages = _merged_intervals(start, end, outages)
    maintenance = _merged_intervals(start, end, maintenance)
    result = sum(right - left for left, right in outages)
    i = j = 0
    while i < len(outages) and j < len(maintenance):
        left, right = outages[i]
        planned_start, planned_end = maintenance[j]
        result -= max(0, min(right, planned_end) - max(left, planned_start))
        if right <= planned_end:
            i += 1
        if planned_end <= right:
            j += 1
    return result
