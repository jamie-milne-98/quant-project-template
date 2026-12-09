"""Point-in-time features.

Every feature at time t must use only information available at t. Use the
look-ahead tests in ``tests/`` to check new features.
"""

from __future__ import annotations

import numpy as np
import pandas as pd


def log_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Log returns r_t = ln(P_t / P_{t-1})."""
    return np.log(prices / prices.shift(1))


def momentum(prices: pd.DataFrame, window: int, skip: int = 0) -> pd.DataFrame:
    """Total return over ``window`` periods, optionally skipping the most recent ``skip``."""
    return prices.shift(skip) / prices.shift(window) - 1


def rolling_volatility(returns: pd.DataFrame, window: int, annualise: int = 252) -> pd.DataFrame:
    """Rolling standard deviation of returns, annualised."""
    return returns.rolling(window).std() * np.sqrt(annualise)


def cross_sectional_zscore(df: pd.DataFrame) -> pd.DataFrame:
    """Standardise each row (date) across assets."""
    mean = df.mean(axis=1)
    std = df.std(axis=1)
    return df.sub(mean, axis=0).div(std, axis=0)
