"""A minimal vectorised backtester.

Weights decided at the close of day t earn the return of day t+1. That one-day
lag is what keeps the backtest free of look-ahead bias.
"""

from __future__ import annotations

import pandas as pd


def run_backtest(
    weights: pd.DataFrame,
    returns: pd.DataFrame,
    cost_bps: float = 0.0,
    slippage_bps: float = 0.0,
) -> pd.DataFrame:
    """Return a DataFrame with gross return, costs, net return and turnover per period."""
    weights, returns = weights.align(returns, join="inner")
    held = weights.shift(1).fillna(0.0)
    gross = (held * returns).sum(axis=1)
    turnover = weights.diff().abs().sum(axis=1).fillna(weights.abs().sum(axis=1))
    costs = turnover.shift(1).fillna(0.0) * (cost_bps + slippage_bps) / 1e4
    net = gross - costs
    return pd.DataFrame({"gross": gross, "costs": costs, "net": net, "turnover": turnover})
