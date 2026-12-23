def reserve(stock, now, amount):
    if amount <= 0:
        raise ValueError("invalid quantity")
    order = sorted(range(len(stock)), key=lambda i: (stock[i][1], stock[i][0]))
    result = []
    updates = []
    for i in order:
        batch, expiry, count = stock[i]
        if expiry <= now or count <= 0:
            continue
        take = min(amount, count)
        result.append((batch, take))
        updates.append((i, (batch, expiry, count - take)))
        amount -= take
        if not amount:
            for index, updated_batch in updates:
                stock[index] = updated_batch
            return result
    raise ValueError("insufficient stock")
