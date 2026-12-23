from collections import defaultdict
from heapq import heappop, heappush


def route(edges, start, target):
    graph = defaultdict(list)
    for a, b, cost in edges:
        graph[a].append((b, cost))
    queue = [(0, [start])]
    visited = {start}
    while queue:
        total, path = heappop(queue)
        if path[-1] == target:
            return path
        for nxt, cost in graph[path[-1]]:
            if nxt in visited:
                continue
            visited.add(nxt)
            heappush(queue, (total + cost, path + [nxt]))
    return None
