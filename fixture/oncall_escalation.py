def owner(shifts, hour, excluded):
    eligible = []
    for name, start, end, priority in shifts:
        if name in excluded:
            continue
        if start <= hour < end:
            eligible.append((priority, name))
    if not eligible:
        return None
    return max(eligible)[1]
