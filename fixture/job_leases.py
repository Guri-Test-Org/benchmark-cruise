def active(events, now):
    leases = {}
    for at, action, key, worker, ttl in events:
        if at > now:
            continue
        lease = leases.get(key)
        live = lease is not None and lease[1] > at
        if action == 'claim' and not live:
            leases[key] = worker, at + ttl
        elif live and lease[0] == worker:
            if action == 'renew':
                leases[key] = worker, at + ttl
            elif action == 'release':
                del leases[key]
    return {k: v for k, v in leases.items() if v[1] > now}
