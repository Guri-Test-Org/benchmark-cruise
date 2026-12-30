def project(changes):
    cache = {}
    history = {}
    for key, version, data in changes:
        identity = (key, version)
        if identity in history:
            if history[identity] != data:
                raise ValueError(f"Conflicting payloads for {key!r} at version {version!r}")
        else:
            history[identity] = data

        if key not in cache or version > cache[key][0]:
            cache[key] = (version, data)
    return {key: data for key, (_, data) in cache.items() if data is not None}
