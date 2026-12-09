"""Data integrity checks: run these before any modelling."""

from __future__ import annotations

import pandas as pd


def check_monotonic_index(df: pd.DataFrame) -> None:
    """Raise if the index is not strictly increasing (duplicates or unsorted timestamps)."""
    if not df.index.is_monotonic_increasing or df.index.has_duplicates:
        raise ValueError("Index must be sorted and unique.")


def missing_report(df: pd.DataFrame) -> pd.Series:
    """Fraction of missing values per column, worst first."""
    return df.isna().mean().sort_values(ascending=False)


def check_survivorship(universe: pd.DataFrame, delisted: set[str]) -> bool:
    """Return True if the universe includes at least one delisted asset.

    A universe built only from today's constituents is survivorship-biased.
    ``universe`` is expected to have asset identifiers as columns.
    """
    return bool(delisted & set(universe.columns))
