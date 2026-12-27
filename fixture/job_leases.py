def active(events, now):
    leases = {}
    for at, action, key, worker, ttl in events:
        lease = leases.get(key)
        if action == 'claim':
            if lease is None or lease[1] <= at:
                leases[key] = worker, at + ttl
        elif lease is not None and lease[0] == worker and lease[1] > at:
            if action == 'renew':
                leases[key] = worker, at + ttl
            elif action == 'release':
                del leases[key]
    return {k: v for k, v in leases.items() if v[1] > now}
