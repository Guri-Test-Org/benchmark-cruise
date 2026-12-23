from collections import deque


def alerts(rows, window, minimum, threshold):
    history = deque()
    volume = errors = 0
    result = []
    for at, count, failed in rows:
        if failed > count:
            raise ValueError("invalid bucket")
        history.append((at, count, failed))
        volume += count
        errors += failed
        while history and history[0][0] < at - window:
            _, old, bad = history.popleft()
            volume -= old
            errors -= bad
        if volume >= minimum and errors * 10000 > threshold * volume:
            result.append(at)
    return result
