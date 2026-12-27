def active(events, now):
    leases = {}
    for at, action, key, worker, ttl in events:
        if action == 'claim':
            if key not in leases or leases[key][1] <= at:
                leases[key] = worker, at + ttl
        elif action == 'renew':
            if key in leases and leases[key][0] == worker:
                leases[key] = worker, at + ttl
        elif action == 'release':
            leases.pop(key, None)
    return {k: v for k, v in leases.items() if v[1] > now}
