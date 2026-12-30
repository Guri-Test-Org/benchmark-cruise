def split(amount, weights):
    if amount < 0 or not weights or min(weights.values()) <= 0:
        raise ValueError('invalid settlement')
    total = sum(weights.values())
    shares = {k: divmod(amount * w, total) for k, w in weights.items()}
    result = {k: int(quotient) for k, (quotient, _) in shares.items()}
    residual = amount - sum(result.values())
    order = sorted(result, key=lambda k: (-shares[k][1], k))
    for k in order[:residual]:
        result[k] += 1
    return result
