"""Accepted event formats for replica_watermark ingestion."""

SUPPORTED = ('json', 'csv', 'parquet', 'ndjson')


def accepts(fmt: str) -> bool:
    """Match a normalized format against the supported codecs."""
    return fmt.strip().lower() in SUPPORTED
