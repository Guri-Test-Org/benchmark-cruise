def deliver(rows, window):
    sent = []
    previous_at = None
    for at, tenant, topic in rows:
        if previous_at is not None and at < previous_at:
            raise ValueError("Delivery timestamps must be nondecreasing")
        previous_at = at
        if sent:
            last_at, last_tenant, last_topic = sent[-1]
            if (tenant, topic) == (last_tenant, last_topic) and at - last_at < window:
                continue
        sent.append((at, tenant, topic))
    return sent
