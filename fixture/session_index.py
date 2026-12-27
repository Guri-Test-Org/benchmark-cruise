from collections import defaultdict


def sessions(events, timeout):
    if timeout < 0:
        raise ValueError("invalid timeout")
    groups = defaultdict(list)
    for user, at in sorted(events):
        spans = groups[user]
        if not spans or at - spans[-1][1] > timeout:
            spans.append((at, at, 1))
        elif at != spans[-1][1]:
            start, _, count = spans[-1]
            spans[-1] = start, at, count + 1
    return dict(groups)
