def watermark(committed, events):
    result = committed.copy()
    for shard, offset in events:
        current = result.get(shard, -1)
        if current + 1 == offset:
            result[shard] = offset
    return result
