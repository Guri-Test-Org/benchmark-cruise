from collections import defaultdict


def delta(local, remote):
    uploads = {p for p in local if local[p] != remote.get(p)}
    removed = set(remote) - set(local)
    moves = []
    added_by_metadata = defaultdict(list)
    removed_by_metadata = defaultdict(list)
    for path in local.keys() - remote.keys():
        added_by_metadata[local[path]].append(path)
    for path in removed:
        removed_by_metadata[remote[path]].append(path)

    for metadata, destinations in added_by_metadata.items():
        sources = removed_by_metadata.get(metadata, ())
        if len(destinations) == len(sources) == 1:
            source, = sources
            path, = destinations
            removed.remove(source)
            uploads.remove(path)
            moves.append((source, path))
    return sorted(uploads), sorted(removed), sorted(moves)
