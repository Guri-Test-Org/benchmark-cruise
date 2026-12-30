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
                raise ValueError('end without a matching start')
            if stack[-1] != name:
                raise ValueError('mismatched span end')
            stack.pop()
        previous = at
    if stack:
        raise ValueError('unclosed span')
    return dict(totals)
