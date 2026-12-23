from collections import defaultdict


def delta(local, remote):
    uploads = {p for p in local if local[p] != remote.get(p)}
    removed = set(remote) - set(local)
    moves = []
    sources = defaultdict(list)
    destinations = defaultdict(list)
    for path in removed:
        sources[remote[path]].append(path)
    for path in set(local) - set(remote):
        destinations[local[path]].append(path)
    for metadata, paths in destinations.items():
        candidates = sources.get(metadata, ())
        if len(paths) == len(candidates) == 1:
            path, = paths
            source, = candidates
            removed.remove(source)
            uploads.remove(path)
            moves.append((source, path))
    return sorted(uploads), sorted(removed), sorted(moves)
