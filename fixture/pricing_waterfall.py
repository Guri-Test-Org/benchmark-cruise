def price(usage, tiers):
    if usage < 0:
        raise ValueError('negative usage')

    widths_and_rates = []
    previous_upper = 0
    has_unlimited = False
    for upper, rate in tiers:
        if has_unlimited:
            raise ValueError('unlimited tier must be final')
        if rate < 0:
            raise ValueError('negative rate')
        if upper is None:
            has_unlimited = True
            widths_and_rates.append((None, rate))
        else:
            if upper < 0 or (widths_and_rates and upper <= previous_upper):
                raise ValueError('finite bounds must be nonnegative and strictly increasing')
            widths_and_rates.append((upper - previous_upper, rate))
            previous_upper = upper
    if not has_unlimited:
        raise ValueError('missing unlimited tier')

    cost = 0
    for width, rate in widths_and_rates:
        units = usage if width is None else min(usage, width)
        cost += units * rate
        usage -= units
        if usage == 0:
            break
    return cost
