from collections import defaultdict


def delta(local, remote):
    added = local.keys() - remote.keys()
    uploads = added | {path for path in local.keys() & remote.keys()
                       if local[path] != remote[path]}
    removed = remote.keys() - local.keys()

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
            source, = sources
            destination, = destinations
            removed.remove(source)
            uploads.remove(destination)
            moves.append((source, destination))
    return sorted(uploads), sorted(removed), sorted(moves)
