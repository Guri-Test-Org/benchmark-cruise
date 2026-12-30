def remaining(header, age):
    ttl = 0
    shared_ttl = None
    for item in header.split(','):
        key, _, value = item.strip().partition('=')
        key = key.lower()
        if key in ('private', 'no-store', 'no-cache'):
            return 0
        if key in ('max-age', 's-maxage'):
            if not (value.isascii() and value.isdecimal()):
                return 0
            try:
                seconds = int(value)
            except ValueError:
                return 0
            if key == 's-maxage':
                shared_ttl = seconds
            else:
                ttl = seconds
    if shared_ttl is not None:
        ttl = shared_ttl
    return max(0, ttl - age)
