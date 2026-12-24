def transitions(events):
    active = set()
    streak = {}
    changes = []
    for name, minute, failing in events:
        if failing == (name in active):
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
