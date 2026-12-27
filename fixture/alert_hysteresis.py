def transitions(events):
    active = set()
    streak = {}
    previous_minute = {}
    changes = []
    for name, minute, failing in events:
        if name in previous_minute and minute - previous_minute[name] > 5:
            streak[name] = 0
        previous_minute[name] = minute
        if failing == (name in active):
            streak[name] = 0
            continue
        streak[name] = streak.get(name, 0) + 1
        if streak[name] >= 2:
            if failing:
                active.add(name)
            else:
                active.remove(name)
            changes.append((name, minute, failing))
            streak[name] = 0
    return changes
