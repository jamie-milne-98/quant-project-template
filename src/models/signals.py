"""Turn model scores into tradable signals."""

from __future__ import annotations

import pandas as pd


def rank_long_short(scores: pd.DataFrame, quantile: float = 0.2) -> pd.DataFrame:
    """Equal-weight long the top quantile and short the bottom quantile each date.

    Each row's weights sum to zero, with gross exposure of 2 (1 long, 1 short).
    """
    ranks = scores.rank(axis=1, pct=True)
    longs = (ranks > 1 - quantile).astype(float)
    shorts = (ranks <= quantile).astype(float)
    longs = longs.div(longs.sum(axis=1).replace(0, 1), axis=0)
    shorts = shorts.div(shorts.sum(axis=1).replace(0, 1), axis=0)
    return longs - shorts
