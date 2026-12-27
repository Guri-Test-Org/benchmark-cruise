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
