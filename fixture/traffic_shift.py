from collections import deque
from itertools import groupby
from numbers import Integral
from operator import itemgetter


def alerts(rows, window, minimum, threshold):
    history = deque()
    volume = errors = 0
    result = []
    timestamp = itemgetter(0)
    for at, buckets in groupby(sorted(rows, key=timestamp), key=timestamp):
        count = failed = 0
        for _, requests, failures in buckets:
            if (not isinstance(requests, Integral) or isinstance(requests, bool)
                    or not isinstance(failures, Integral) or isinstance(failures, bool)
                    or requests < 0 or failures < 0 or failures > requests):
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
