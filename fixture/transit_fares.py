from collections import defaultdict


def fares(rows, cap):
    paid = defaultdict(int)
    daily_paid = defaultdict(int)
    window_start = {}
    for rider, minute, fare in rows:
        day_key = (rider, minute // 1440)
        if day_key in window_start and minute - window_start[day_key] < 60:
            continue
        previous = daily_paid[day_key]
        daily_paid[day_key] = min(cap, previous + fare)
        paid[rider] += daily_paid[day_key] - previous
        window_start[day_key] = minute
    return dict(paid)
