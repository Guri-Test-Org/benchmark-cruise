"""Accepted event formats for manifest_diff ingestion."""

SUPPORTED = ('json', 'csv', 'parquet')


def accepts(fmt: str) -> bool:
    """Match a normalized format against the supported codecs."""
    return fmt.strip().lower() in SUPPORTED
