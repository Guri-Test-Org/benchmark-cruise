from collections import defaultdict


def fares(rows, cap):
    daily_paid = defaultdict(int)
    window_start = {}
    for rider, minute, fare in rows:
        rider_day = (rider, minute // 1440)
        if rider_day not in window_start or minute - window_start[rider_day] >= 60:
            daily_paid[rider_day] = min(cap, daily_paid[rider_day] + fare)
            window_start[rider_day] = minute

    totals = defaultdict(int)
    for (rider, _), amount in daily_paid.items():
        totals[rider] += amount
    return dict(totals)
