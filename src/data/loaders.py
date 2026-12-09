"""Data fetchers and I/O helpers.

Raw data is immutable: write it once to ``data/raw`` and derive everything else from it.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd


def save_raw(df: pd.DataFrame, name: str, raw_dir: str | Path = "data/raw") -> Path:
    """Write a raw dump as parquet. Refuses to overwrite existing raw files."""
    path = Path(raw_dir) / f"{name}.parquet"
    if path.exists():
        raise FileExistsError(f"Raw data is immutable; {path} already exists.")
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(path)
    return path


def load_parquet(path: str | Path) -> pd.DataFrame:
    """Load a parquet file into a DataFrame."""
    return pd.read_parquet(path)


def fetch_prices(tickers: list[str], start: str, end: str) -> pd.DataFrame:
    """Fetch prices from your data provider. Replace with a real implementation."""
    raise NotImplementedError("Implement a fetcher for your data source.")
