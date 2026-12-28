def waves(graph, targets):
    pending = set()
    worklist = list(targets)
    while worklist:
        service = worklist.pop()
        if service in pending:
            continue
        pending.add(service)
        worklist.extend(graph[service])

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
