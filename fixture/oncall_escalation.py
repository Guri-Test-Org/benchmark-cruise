def owner(shifts, hour, excluded):
    eligible = []
    for name, start, end, priority in shifts:
        if name in excluded:
            continue
        if start <= hour < end or (start > end and (hour >= start or hour < end)):
            eligible.append((priority, name))
    if not eligible:
        return None
    return min(eligible, key=lambda item: (-item[0], item[1]))[1]
