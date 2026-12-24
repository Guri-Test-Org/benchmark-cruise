def deliver(rows, window):
    sent = []
    last = {}
    for at, tenant, topic in rows:
        if topic not in last or at - last[topic] >= window:
            sent.append((at, tenant, topic))
        last[topic] = at
    return sent
