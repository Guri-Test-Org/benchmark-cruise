def pack(rows, budget, cap):
    if min(budget, cap) <= 0:
        raise ValueError("invalid limit")
    result, batch = [], []
    used = 0
    for key, size in rows:
        if batch and (used + size >= budget or len(batch) >= cap):
            result.append(batch)
            batch, used = [], 0
        batch.append(key)
        used += size
    if batch:
        result.append(batch)
    return result
