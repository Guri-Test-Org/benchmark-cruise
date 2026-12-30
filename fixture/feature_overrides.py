from copy import deepcopy


def overlay(defaults, override):
    result = deepcopy(defaults)
    for key, value in override.items():
        if value is None:
            result.pop(key, None)
        elif isinstance(value, dict):
            base = defaults.get(key)
            result[key] = overlay(base if isinstance(base, dict) else {}, value)
        else:
            result[key] = deepcopy(value)
    return result
