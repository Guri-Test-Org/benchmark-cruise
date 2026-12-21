def project(changes):
    latest = {}
    seen = {}
    for key, version, data in changes:
        revision = (key, version)
        if revision in seen and seen[revision] != data:
            raise ValueError(f"Conflicting payloads for {key!r} at version {version!r}")
        seen[revision] = data

        if key not in latest or version > latest[key][0]:
            if data is not None and key in latest and latest[key][1] is None:
                # A restored key reenters the projection at the end.
                del latest[key]
            latest[key] = (version, data)

    return {key: data for key, (_, data) in latest.items() if data is not None}
