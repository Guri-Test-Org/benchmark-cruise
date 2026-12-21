from collections import deque
from itertools import groupby
from operator import itemgetter


def alerts(rows, window, minimum, threshold):
    history = deque()
    volume = errors = 0
    result = []
    for at, buckets in groupby(rows, key=itemgetter(0)):
        count = failed = 0
        for _, bucket_count, bucket_failed in buckets:
            if not 0 <= bucket_failed <= bucket_count:
                raise ValueError("invalid bucket")
            count += bucket_count
            failed += bucket_failed
        history.append((at, count, failed))
        volume += count
        errors += failed
        while history and history[0][0] <= at - window:
            _, old, bad = history.popleft()
            volume -= old
            errors -= bad
        if volume >= minimum and errors * 10000 > threshold * volume:
            result.append(at)
    return result
