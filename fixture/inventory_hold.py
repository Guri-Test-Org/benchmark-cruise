def reserve(stock, now, amount):
    if amount <= 0:
        raise ValueError("invalid quantity")
    order = sorted(range(len(stock)), key=lambda i: stock[i][1])
    result = []
    for i in order:
        batch, expiry, count = stock[i]
        if expiry <= now or count <= 0:
            continue
        take = min(amount, count)
        result.append((batch, take))
        stock[i] = (batch, expiry, count - take)
        amount -= take
        if not amount:
            return result
    raise ValueError("insufficient stock")
