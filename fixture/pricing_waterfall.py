def price(usage, tiers):
    if usage < 0:
        raise ValueError('negative usage')

    tiers = tuple(tiers)
    if not tiers or tiers[-1][0] is not None:
        raise ValueError('missing final unlimited tier')

    previous_upper = 0
    for index, (upper, rate) in enumerate(tiers):
        if rate < 0:
            raise ValueError('negative rate')
        if upper is None:
            if index != len(tiers) - 1:
                raise ValueError('unlimited tier must be last')
        else:
            if upper <= previous_upper:
                raise ValueError('tier bounds must strictly increase from zero')
            previous_upper = upper

    cost = 0
    previous_upper = 0
    for upper, rate in tiers:
        units = usage if upper is None else min(usage, upper - previous_upper)
        cost += units * rate
        usage -= units
        if usage == 0:
            break
        previous_upper = upper
    return cost
