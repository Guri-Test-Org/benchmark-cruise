def price(usage, tiers):
    if usage < 0:
        raise ValueError('negative usage')

    tiers = list(tiers)
    if not tiers or tiers[-1][0] is not None:
        raise ValueError('schedule must end with an unlimited tier')

    previous_upper = 0
    for index, (upper, rate) in enumerate(tiers):
        if not rate >= 0:
            raise ValueError('rate must be nonnegative')
        if upper is None:
            if index != len(tiers) - 1:
                raise ValueError('unlimited tier must be last')
        elif not previous_upper < upper < float('inf'):
            raise ValueError('finite bounds must be positive and strictly increasing')
        else:
            previous_upper = upper

    cost = 0
    previous_upper = 0
    for upper, rate in tiers:
        if usage == 0:
            break
        units = usage if upper is None else min(usage, upper - previous_upper)
        cost += units * rate
        usage -= units
        previous_upper = upper
    return cost
