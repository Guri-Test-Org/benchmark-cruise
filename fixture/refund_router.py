def balances(captured, refunds):
    available = captured.copy()
    applied = {}
    for payment, reference, amount in refunds:
        if payment not in available:
            raise ValueError('unknown payment')
        if amount < 0:
            raise ValueError('negative refund')
        key = (payment, reference)
        if key in applied:
            if amount != applied[key]:
                raise ValueError('conflicting refund amount')
            continue
        if amount > available[payment]:
            raise ValueError('excess refund')
        available[payment] -= amount
        applied[key] = amount
    return available
