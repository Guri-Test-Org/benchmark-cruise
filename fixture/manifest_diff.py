def delta(local, remote):
    uploads = {p for p in local if local[p] != remote.get(p)}
    removed = set(remote) - set(local)
    moves = []
    by_hash = {remote[p][0]: p for p in sorted(removed)}
    for path in sorted(uploads):
        source = by_hash.pop(local[path][0], None)
        if source:
            removed.remove(source)
            uploads.remove(path)
            moves.append((source, path))
    return sorted(uploads), sorted(removed), sorted(moves)
