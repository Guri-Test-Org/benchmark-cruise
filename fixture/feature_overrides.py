from copy import deepcopy


def overlay(defaults, override):
    """Apply nested overrides and return a result independent of both inputs."""
    return deepcopy(_merge(defaults, override))


def _merge(defaults, override):
    result = defaults.copy()
    for key, value in override.items():
        if value is None:
            result.pop(key, None)
        elif isinstance(value, dict):
            existing = result.get(key)
            result[key] = _merge(existing if isinstance(existing, dict) else {}, value)
        else:
            result[key] = value
    return result
