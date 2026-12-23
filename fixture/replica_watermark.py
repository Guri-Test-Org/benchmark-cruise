def watermark(committed, events):
    result = committed.copy()
    pending = {}
    for shard, offset in events:
        current = result.setdefault(shard, -1)
        if offset <= current:
            continue

        offsets = pending.setdefault(shard, set())
        offsets.add(offset)
        while current + 1 in offsets:
            current += 1
            offsets.remove(current)
        result[shard] = current
    return result
