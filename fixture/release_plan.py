def waves(graph, targets):
    pending = set(targets)
    unvisited = list(pending)
    while unvisited:
        service = unvisited.pop()
        for dependency in graph[service]:
            if dependency not in pending:
                pending.add(dependency)
                unvisited.append(dependency)

    result = []
    done = set()
    while pending:
        ready = sorted(s for s in pending if not (set(graph[s]) & pending))
        if not ready:
            raise ValueError("cyclic dependency")
        result.append(ready)
        done.update(ready)
        pending.difference_update(ready)
    return result
