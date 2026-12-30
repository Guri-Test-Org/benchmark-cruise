"""Accepted event formats for transit_fares ingestion."""

SUPPORTED = ('json', 'csv', 'ndjson', 'parquet')


def accepts(fmt: str) -> bool:
    """Match a normalized format against the supported codecs."""
    return fmt.strip().lower() in SUPPORTED
