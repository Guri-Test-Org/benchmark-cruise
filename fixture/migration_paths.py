from collections import defaultdict
from heapq import heappop, heappush


def route(edges, start, target):
    """Rank routes by nonnegative total risk, then hops, then path."""
    graph = defaultdict(list)
    for a, b, cost in edges:
        graph[a].append((b, cost))
    queue = [(0, 0, [start])]
    settled = set()
    while queue:
        total, hops, path = heappop(queue)
        node = path[-1]
        if node in settled:
            continue
        settled.add(node)
        if node == target:
            return path
        for nxt, cost in graph[node]:
            if nxt not in settled:
                heappush(queue, (total + cost, hops + 1, path + [nxt]))
    return None
