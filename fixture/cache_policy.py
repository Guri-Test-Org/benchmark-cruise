def remaining(header, age):
    ttl = 0
    for item in header.split(','):
        key, _, value = item.strip().partition('=')
        if key in ('private', 'no-store', 'no-cache'):
            return 0
        if key in ('max-age', 's-maxage'):
            try:
                ttl = int(value)
            except ValueError:
                return 0
    return max(0, ttl - age)
