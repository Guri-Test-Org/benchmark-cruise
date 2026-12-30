def waves(graph, targets):
    pending = set(targets)
    worklist = list(pending)
    while worklist:
        for dependency in graph[worklist.pop()]:
            if dependency not in pending:
                pending.add(dependency)
                worklist.append(dependency)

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
