from collections.abc import Mapping
from copy import deepcopy


def _copy_value(value, memo):
    if id(value) in memo:
        return memo[id(value)]
    if isinstance(value, Mapping):
        result = {}
        memo[id(value)] = result
        result.update((deepcopy(key, memo), _copy_value(item, memo))
                      for key, item in value.items())
        return result
    if isinstance(value, list):
        result = []
        memo[id(value)] = result
        result.extend(_copy_value(item, memo) for item in value)
        return result
    if type(value) is tuple:
        items = [_copy_value(item, memo) for item in value]
        if id(value) in memo:
            return memo[id(value)]
        result = tuple(items)
        memo[id(value)] = result
        return result
    return deepcopy(value, memo)


def overlay(defaults, override):
    result = _copy_value(defaults, {})
    for key, value in override.items():
        if value is None:
            result.pop(key, None)
        elif isinstance(value, Mapping):
            base = defaults.get(key)
            result[key] = overlay(base if isinstance(base, Mapping) else {}, value)
        else:
            result[key] = _copy_value(value, {})
    return result
