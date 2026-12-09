"""Time-series aware train/test splitting."""

from __future__ import annotations

from collections.abc import Iterator

import numpy as np


def walk_forward_splits(
    n: int, train_size: int, test_size: int, embargo: int = 0
) -> Iterator[tuple[np.ndarray, np.ndarray]]:
    """Yield (train_idx, test_idx) for rolling walk-forward validation.

    ``embargo`` drops observations between train and test so that labels that
    overlap the boundary cannot leak.
    """
    start = 0
    while start + train_size + embargo + test_size <= n:
        train_idx = np.arange(start, start + train_size)
        test_start = start + train_size + embargo
        test_idx = np.arange(test_start, test_start + test_size)
        yield train_idx, test_idx
        start += test_size
