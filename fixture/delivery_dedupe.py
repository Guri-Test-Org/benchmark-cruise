def deliver(rows, window):
    sent = []
    last = {}
    previous = None
    for at, tenant, topic in rows:
        if previous is not None and at < previous:
            raise ValueError("Delivery timestamps must be nondecreasing")
        previous = at

        key = (tenant, topic)
        if key not in last or at - last[key] >= window:
            sent.append((at, tenant, topic))
            last[key] = at
    return sent
