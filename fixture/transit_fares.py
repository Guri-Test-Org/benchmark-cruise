from collections import defaultdict


MINUTES_PER_DAY = 24 * 60


def fares(rows, cap):
    paid = defaultdict(int)
    daily_paid = defaultdict(int)
    latest_paid = {}
    for rider, minute, fare in rows:
        day = rider, minute // MINUTES_PER_DAY
        if day in latest_paid and minute - latest_paid[day] < 60:
            continue

        charge = min(fare, cap - daily_paid[day])
        daily_paid[day] += charge
        paid[rider] += charge
        if charge > 0:
            latest_paid[day] = minute
    return dict(paid)
