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
        candidate = heappop(queue)
        total, hops, path = candidate
        node = path[-1]
        if candidate != best[node]:
            continue
        if node == target:
            return path
        for nxt, cost in graph[node]:
            next_candidate = (total + cost, hops + 1, path + [nxt])
            if nxt not in best or next_candidate < best[nxt]:
                best[nxt] = next_candidate
                heappush(queue, next_candidate)
    return None
