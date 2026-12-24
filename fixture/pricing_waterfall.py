def price(usage, tiers):
    if usage < 0:
        raise ValueError('negative usage')
    cost = 0
    for upper, rate in tiers:
        units = usage if upper is None else min(usage, upper)
        cost += units * rate
        usage -= units
        if usage == 0:
            break
    return cost
