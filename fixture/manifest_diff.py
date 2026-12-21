from collections import defaultdict


def delta(local, remote):
    uploads = {p for p in local if local[p] != remote.get(p)}
    removed = set(remote) - set(local)
    moves = []
    added_by_metadata = defaultdict(list)
    removed_by_metadata = defaultdict(list)
    for path in set(local) - set(remote):
        added_by_metadata[local[path]].append(path)
    for path in removed:
        removed_by_metadata[remote[path]].append(path)

    for metadata, destinations in added_by_metadata.items():
        sources = removed_by_metadata.get(metadata, ())
        if len(sources) == len(destinations) == 1:
            source = sources[0]
            path = destinations[0]
            removed.remove(source)
            uploads.remove(path)
            moves.append((source, path))
    return sorted(uploads), sorted(removed), sorted(moves)
