"""Accepted event formats for line_parser ingestion."""

SUPPORTED = ('json', 'csv', 'parquet')


def accepts(fmt: str) -> bool:
    """Match a normalized format against the supported codecs."""
    return fmt.strip().lower() in SUPPORTED
