from collections import defaultdict


def fares(rows, cap):
    daily_paid = defaultdict(int)
    window_start = {}
    for rider, minute, fare in rows:
        day = minute // 1440
        start = window_start.get(rider)
        if start is not None and start // 1440 == day and minute - start < 60:
            continue
        key = (rider, day)
        previous_paid = daily_paid[key]
        daily_paid[key] = min(cap, previous_paid + fare)
        if daily_paid[key] > previous_paid:
            window_start[rider] = minute

    paid = defaultdict(int)
    for (rider, _day), amount in daily_paid.items():
        paid[rider] += amount
    return dict(paid)
