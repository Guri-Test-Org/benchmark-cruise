"""Select the input batch before processing a tenant’s events."""

def tenant_batch(records, tenant):
    seen = set()
    selected = []
    for row in records:
        if row["tenant"] != tenant:
            continue
        event_id = row["event_id"]
        if event_id in seen:
            continue
        seen.add(event_id)
        selected.append(row)
    return selected
