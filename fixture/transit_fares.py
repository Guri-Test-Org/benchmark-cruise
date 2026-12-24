from collections import defaultdict


def fares(rows, cap):
    paid = defaultdict(int)
    latest = {}
    for rider, minute, fare in rows:
        if rider not in latest or minute - latest[rider] >= 60:
            paid[rider] = min(cap, paid[rider] + fare)
        latest[rider] = minute
    return dict(paid)
