def remaining(header, age):
    lifetimes = {}
    for item in header.split(','):
        key, _, value = item.strip().partition('=')
        key = key.strip().lower()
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
    return int(max(0, ttl - max(0, age)))
