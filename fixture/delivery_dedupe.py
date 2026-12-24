def deliver(rows, window):
    sent = []
    last_delivery = {}
    previous_at = None
    for at, tenant, topic in rows:
        if previous_at is not None and at < previous_at:
            raise ValueError("Delivery timestamps must be nondecreasing")
        previous_at = at

        key = (tenant, topic)
        if key not in last_delivery or at - last_delivery[key] >= window:
            sent.append((at, tenant, topic))
            last_delivery[key] = at
    return sent
