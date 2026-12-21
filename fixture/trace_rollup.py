from collections import defaultdict


def durations(events):
    totals = defaultdict(int)
    stack = []
    previous = None
    for at, action, name in events:
        if previous is not None and at < previous:
            raise ValueError('clock regression')
        if stack:
            totals[stack[-1]] += at - previous
        if action == 'start':
            stack.append(name)
        else:
            if not stack:
                raise ValueError('close without an active span')
            if stack[-1] != name:
                raise ValueError('close does not match the active span')
            stack.pop()
        previous = at
    if stack:
        raise ValueError('trace ended with open spans')
    return dict(totals)
