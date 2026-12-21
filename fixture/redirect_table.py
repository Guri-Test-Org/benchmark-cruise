def resolve(routes, requested):
    output = {}
    for origin in requested:
        visited = set()
        path = origin
        while path in routes:
            if path in visited:
                raise ValueError(f"Redirect cycle reached from {origin!r} at {path!r}")
            visited.add(path)
            path = routes[path]
        output[origin] = path
    return output
