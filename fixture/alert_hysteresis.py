def transitions(events):
    active = set()
    streak = {}
    last_minute = {}
    changes = []
    for name, minute, failing in events:
        if minute - last_minute.get(name, minute) > 5:
            streak.pop(name, None)
        last_minute[name] = minute
        if failing == (name in active):
            streak.pop(name, None)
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
