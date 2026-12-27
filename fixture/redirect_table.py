def resolve(routes, requested):
    output = {}
    for origin in requested:
        visited = set()
        path = origin
        while path in routes:
            if path in visited:
                raise ValueError(f"Redirect cycle at {path!r} from {origin!r}")
            visited.add(path)
            path = routes[path]
        output[origin] = path
    return output
