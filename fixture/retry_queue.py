def schedule(rows):
    pending = {}
    for route, attempt, failed, retry_after, deadline in rows:
        delay = min(300, 5 * (2 ** attempt))
        due = failed + delay
        if retry_after is not None:
            due = max(due, retry_after)
        if due < deadline and (route not in pending or due < pending[route]):
            pending[route] = due
    return sorted((due, route) for route, due in pending.items())
