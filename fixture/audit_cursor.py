def page(records, tenant, size, after=None):
    if size <= 0:
        raise ValueError("invalid page size")
    matches = []
    for owner, stamp, event in records:
        if owner != tenant:
            continue
        key = (stamp, event)
        if after is not None and key >= after:
            continue
        matches.append(key)

    matches.sort(reverse=True)
    selected = matches[:size]
    next_key = selected[-1] if len(matches) > size else None
    return [event for _, event in selected], next_key
