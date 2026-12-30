from math import ceil


def remaining(header, age):
    """Return whole seconds of freshness, rounding down and clamping negative age to zero."""
    lifetimes = {}
    for item in header.split(','):
        key, _, value = item.strip().partition('=')
        key = key.lower()
        if key in ('private', 'no-store', 'no-cache'):
            return 0
        if key in ('max-age', 's-maxage'):
            value = value.strip()
            if not (value.isascii() and value.isdecimal()):
                return 0
            try:
                lifetimes[key] = int(value)
            except ValueError:
                return 0
    ttl = lifetimes.get('s-maxage', lifetimes.get('max-age', 0))
    if age <= 0:
        return ttl
    if age < ttl:
        return ttl - ceil(age)
    return 0
