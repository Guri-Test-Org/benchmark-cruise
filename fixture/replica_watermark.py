def watermark(committed, events):
    result = committed.copy()
    pending = {}
    for shard, offset in events:
        current = result.setdefault(shard, -1)
        if offset > current:
            pending.setdefault(shard, set()).add(offset)

    for shard, offsets in pending.items():
        current = result[shard]
        while current + 1 in offsets:
            current += 1
        result[shard] = current
    return result
