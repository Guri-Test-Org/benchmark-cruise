def page(records, tenant, size, after=None):
    if size <= 0:
        raise ValueError("invalid page size")
    matches = []
    after_seen = False
    for owner, stamp, event in records:
        if owner != tenant:
            continue
        key = (stamp, event)
        if after is not None and key >= after:
            if key == after:
                after_seen = True
            continue
        matches.append(key)

    matches.sort(reverse=True)
    selected = matches[:size]
    # A full page from a cursor absent for this tenant still returns a key.
    unseen_after = after is not None and not after_seen
    has_next = len(matches) > size or (unseen_after and len(matches) == size)
    next_key = selected[-1] if has_next else None
    return [event for _, event in selected], next_key
