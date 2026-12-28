from collections import defaultdict
from heapq import heappop, heappush


def route(edges, start, target):
    graph = defaultdict(list)
    for a, b, cost in edges:
        graph[a].append((b, cost))
    initial = (0, 0, [start])
    queue = [initial]
    best = {start: initial}
    while queue:
        entry = heappop(queue)
        total, hops, path = entry
        current = path[-1]
        if entry != best[current]:
            continue
        if current == target:
            return path
        for nxt, cost in graph[current]:
            candidate = (total + cost, hops + 1, path + [nxt])
            if nxt not in best or candidate < best[nxt]:
                best[nxt] = candidate
                heappush(queue, candidate)
    return None
