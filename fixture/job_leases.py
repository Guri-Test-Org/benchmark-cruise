def active(events, now):
    leases = {}
    for at, action, key, worker, ttl in events:
        if action == 'claim':
            if key not in leases or leases[key][1] <= at:
                leases[key] = worker, at + ttl
        elif action in ('renew', 'release'):
            lease = leases.get(key)
            if lease is None or lease[0] != worker or lease[1] <= at:
                continue
            if action == 'renew':
                leases[key] = worker, at + ttl
            else:
                del leases[key]
    return {k: v for k, v in leases.items() if v[1] > now}
