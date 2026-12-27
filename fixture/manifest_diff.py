from collections import defaultdict


def delta(local, remote):
    added = set(local) - set(remote)
    uploads = added | {p for p in local.keys() & remote.keys() if local[p] != remote[p]}
    removed = set(remote) - set(local)

    added_by_metadata = defaultdict(list)
    removed_by_metadata = defaultdict(list)
    for path in added:
        added_by_metadata[local[path]].append(path)
    for path in removed:
        removed_by_metadata[remote[path]].append(path)

    moves = []
    for metadata, destinations in added_by_metadata.items():
        sources = removed_by_metadata.get(metadata, ())
        if len(destinations) == len(sources) == 1:
            source, destination = sources[0], destinations[0]
            removed.remove(source)
            uploads.remove(destination)
            moves.append((source, destination))
    return sorted(uploads), sorted(removed), sorted(moves)
