def retained(snapshots, days):
    if days < 0:
        raise ValueError('negative retention')
    pinned = set()
    latest = {}
    for key, timestamp, locked in snapshots:
        if locked:
            pinned.add(key)
            continue
        day = timestamp // 86400
        if day not in latest or (timestamp, key) > latest[day]:
            latest[day] = timestamp, key
    for day in sorted(latest, reverse=True)[:days]:
        pinned.add(latest[day][1])
    return sorted(pinned)
