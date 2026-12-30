def watermark(committed, events):
    result = committed.copy()
    acknowledged = {}
    for shard, offset in events:
        acknowledged.setdefault(shard, set()).add(offset)

    for shard, offsets in acknowledged.items():
        current = result.get(shard, -1)
        while current + 1 in offsets:
            current += 1
        result[shard] = current
    return result
