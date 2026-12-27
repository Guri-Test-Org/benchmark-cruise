def split(amount, weights):
    if amount < 0 or not weights or min(weights.values()) <= 0:
        raise ValueError('invalid settlement')
    total = sum(weights.values())
    result = {}
    remainders = {}
    for k, w in weights.items():
        result[k], remainders[k] = divmod(amount * w, total)
    residual = amount - sum(result.values())
    order = sorted(result, key=lambda k: (-remainders[k], k))
    for k in order[:residual]:
        result[k] += 1
    return result
