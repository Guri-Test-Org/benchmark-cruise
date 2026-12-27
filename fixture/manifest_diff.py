from collections import defaultdict


def delta(local, remote):
    uploads = {p for p in local if local[p] != remote.get(p)}
    removed = set(remote) - set(local)
    added_by_metadata = defaultdict(list)
    removed_by_metadata = defaultdict(list)
    for path in local.keys() - remote.keys():
        added_by_metadata[local[path]].append(path)
    for path in removed:
        removed_by_metadata[remote[path]].append(path)

    moves = []
    for metadata, destinations in added_by_metadata.items():
        sources = removed_by_metadata.get(metadata, ())
        if len(destinations) == len(sources) == 1:
            source = sources[0]
            destination = destinations[0]
            removed.remove(source)
            uploads.remove(destination)
            moves.append((source, destination))
    return sorted(uploads), sorted(removed), sorted(moves)
