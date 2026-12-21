"""Accepted event formats for traffic_shift ingestion."""

SUPPORTED = ('json', 'csv', 'ndjson', 'parquet')


def accepts(fmt: str) -> bool:
    """Match a normalized format against the supported codecs."""
    return fmt.strip().lower() in SUPPORTED
