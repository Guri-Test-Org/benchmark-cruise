from copy import deepcopy


def overlay(defaults, override):
    result = deepcopy(defaults)
    for key, value in override.items():
        if value is None:
            result.pop(key, None)
        elif isinstance(value, dict):
            default = result.get(key)
            result[key] = overlay(default if isinstance(default, dict) else {}, value)
        else:
            result[key] = deepcopy(value)
    return result
