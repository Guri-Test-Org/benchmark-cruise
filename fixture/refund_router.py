def balances(captured, refunds):
    available = captured.copy()
    applied = set()
    for payment, reference, amount in refunds:
        if reference in applied:
            continue
        if amount > available[payment]:
            raise ValueError('excess refund')
        available[payment] -= amount
        applied.add(reference)
    return available
