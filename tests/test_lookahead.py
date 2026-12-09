"""Look-ahead bias tests.

The core idea: a feature's value at time t must not change when data after t
is altered. Add every new feature to FEATURES below.
"""

import numpy as np
import pandas as pd
import pytest

from src.backtest.engine import run_backtest
from src.features.technical import cross_sectional_zscore, log_returns, momentum, rolling_volatility

FEATURES = {
    "log_returns": log_returns,
    "momentum_20": lambda p: momentum(p, 20),
    "momentum_20_skip_5": lambda p: momentum(p, 20, skip=5),
    "volatility_20": lambda p: rolling_volatility(log_returns(p), 20),
    "zscore_momentum": lambda p: cross_sectional_zscore(momentum(p, 20)),
}


@pytest.mark.parametrize("name", FEATURES)
def test_feature_uses_only_past_data(prices, name):
    cutoff = 200
    future_shocked = prices.copy()
    future_shocked.iloc[cutoff + 1 :] *= 3.0  # tamper with the future

    original = FEATURES[name](prices).iloc[: cutoff + 1]
    tampered = FEATURES[name](future_shocked).iloc[: cutoff + 1]
    pd.testing.assert_frame_equal(original, tampered)


def test_backtest_trades_on_next_period(prices):
    """A perfect-foresight signal must not earn today's return on today's decision."""
    rets = prices.pct_change().fillna(0.0)
    cheating_weights = np.sign(rets)  # knows today's return
    result = run_backtest(cheating_weights, rets)
    # With a one-period lag the cheat earns roughly nothing, not |r| every day.
    assert result["gross"].mean() < rets.abs().sum(axis=1).mean() / 2
