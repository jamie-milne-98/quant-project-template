"""Performance statistics."""

from __future__ import annotations

import numpy as np
import pandas as pd


def sharpe_ratio(returns: pd.Series, periods_per_year: int = 252) -> float:
    """Annualised Sharpe ratio (risk-free rate assumed zero)."""
    std = returns.std()
    if np.isnan(std) or std < 1e-12:
        return float("nan")
    return float(returns.mean() / std * np.sqrt(periods_per_year))


def max_drawdown(returns: pd.Series) -> float:
    """Largest peak-to-trough fall of the compounded equity curve (negative number)."""
    equity = (1 + returns).cumprod()
    return float((equity / equity.cummax() - 1).min())


def annualised_return(returns: pd.Series, periods_per_year: int = 252) -> float:
    """Compound annual growth rate."""
    total = (1 + returns).prod()
    years = len(returns) / periods_per_year
    return float(total ** (1 / years) - 1) if years > 0 else float("nan")


def summary(returns: pd.Series, periods_per_year: int = 252) -> pd.Series:
    """Headline statistics for a return series."""
    return pd.Series(
        {
            "annual_return": annualised_return(returns, periods_per_year),
            "annual_vol": float(returns.std() * np.sqrt(periods_per_year)),
            "sharpe": sharpe_ratio(returns, periods_per_year),
            "max_drawdown": max_drawdown(returns),
        }
    )
