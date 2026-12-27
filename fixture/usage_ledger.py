from collections import defaultdict


def reconcile(rows):
    ledger = {}
    seen = {}
    for account, meter, event, revision, units in rows:
        key = meter, event
        identity = key, revision
        if identity in seen and seen[identity] != units:
            raise ValueError("inconsistent reading")
        seen[identity] = units
        if key not in ledger or revision > ledger[key][0]:
            if units:
                ledger[key] = revision, account, units

    totals = defaultdict(int)
    for _, account, units in ledger.values():
        totals[account] += units
    return dict(totals)
