def downtime(start, end, outages, maintenance):
    result = 0
    for a, b in outages:
        left = max(a, start)
        right = min(b, end)
        if left >= right:
            continue
        lost = right - left
        for c, d in maintenance:
            lost -= max(0, min(d, right) - max(c, left))
        result += max(0, lost)
    return result
