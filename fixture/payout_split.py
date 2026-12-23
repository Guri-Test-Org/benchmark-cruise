def split(amount, weights):
    if amount < 0 or not weights or min(weights.values()) <= 0:
        raise ValueError('invalid settlement')
    total = sum(weights.values())
    shares = {k: amount * w / total for k, w in weights.items()}
    result = {k: int(v) for k, v in shares.items()}
    residual = amount - sum(result.values())
    order = sorted(result, key=lambda k: shares[k] - result[k], reverse=True)
    for k in order[:residual]:
        result[k] += 1
    return result
