"""Accepted event formats for dispatch_windows ingestion."""

SUPPORTED = ('json', 'csv', 'ndjson')


def accepts(fmt: str) -> bool:
    """Match a normalized format against the supported codecs."""
    return fmt.strip().lower() in SUPPORTED
