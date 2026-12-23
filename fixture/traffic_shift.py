from collections import deque
from itertools import groupby


def alerts(rows, window, minimum, threshold):
    history = deque()
    volume = errors = 0
    result = []
    for at, buckets in groupby(rows, key=lambda row: row[0]):
        count = failed = 0
        for _, requests, failures in buckets:
            if requests < 0 or failures < 0 or failures > requests:
                raise ValueError("invalid bucket")
            count += requests
            failed += failures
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
