from collections import defaultdict
from heapq import heappop, heappush


def route(edges, start, target):
    """Return the best path by total cost, hops, then lexicographic order.

    Return None if the target is unreachable. Negative edge costs raise
    ValueError.
    """
    graph = defaultdict(list)
    for a, b, cost in edges:
        if cost < 0:
            raise ValueError("Migration edge costs must be nonnegative")
        graph[a].append((b, cost))
    initial = (0, 0, [start])
    queue = [initial]
    best = {start: initial}
    while queue:
        current = heappop(queue)
        total, hops, path = current
        node = path[-1]
        if current != best[node]:
            continue
        if node == target:
            return path
        for nxt, cost in graph[node]:
            candidate = (total + cost, hops + 1, path + [nxt])
            if nxt not in best or candidate < best[nxt]:
                best[nxt] = candidate
                heappush(queue, candidate)
    return None
