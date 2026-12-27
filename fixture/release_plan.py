def waves(graph, targets):
    dependencies = {}
    worklist = list(targets)
    while worklist:
        service = worklist.pop()
        if service not in dependencies:
            dependencies[service] = set(graph[service])
            worklist.extend(dependencies[service] - dependencies.keys())

    pending = set(dependencies)

    result = []
    done = set()
    while pending:
        ready = sorted(s for s in pending if not (dependencies[s] & pending))
        if not ready:
            raise ValueError("cyclic dependency")
        result.append(ready)
        done.update(ready)
        pending.difference_update(ready)
    return result
