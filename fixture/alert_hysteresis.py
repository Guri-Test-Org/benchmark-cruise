def transitions(events):
    active = set()
    streak = {}
    last_minute = {}
    changes = []
    for name, minute, failing in events:
        previous = last_minute.get(name, minute)
        last_minute[name] = minute
        if failing == (name in active):
            streak[name] = 0
            continue
        if minute - previous > 5:
            streak[name] = 0
        streak[name] = streak.get(name, 0) + 1
        if streak[name] >= 2:
            if failing:
                active.add(name)
            else:
                active.remove(name)
            changes.append((name, minute, failing))
            streak[name] = 0
    return changes
