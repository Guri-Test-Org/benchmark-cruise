def project(changes):
    latest_versions = {}
    payloads = {}
    projection = {}
    for key, version, data in changes:
        revision = (key, version)
        if revision in payloads:
            if payloads[revision] != data:
                raise ValueError("Conflicting payloads for the same key and version")
            continue
        payloads[revision] = data

        if key in latest_versions and version < latest_versions[key]:
            continue
        latest_versions[key] = version
        if data is None:
            projection.pop(key, None)
        else:
            projection[key] = data
    return projection
