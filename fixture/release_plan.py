def waves(graph, targets):
    pending = set(targets)
    worklist = list(pending)
    while worklist:
        service = worklist.pop()
        new_dependencies = set(graph[service]) - pending
        pending.update(new_dependencies)
        worklist.extend(new_dependencies)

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
