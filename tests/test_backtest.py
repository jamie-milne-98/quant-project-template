import numpy as np
import pandas as pd

from src.backtest.engine import run_backtest
from src.backtest.metrics import max_drawdown, sharpe_ratio
from src.models.signals import rank_long_short
from src.models.validation import walk_forward_splits


def test_costs_reduce_returns(prices):
    rets = prices.pct_change().fillna(0.0)
    weights = rank_long_short(rets.rolling(5).mean())
    free = run_backtest(weights, rets)
    costly = run_backtest(weights, rets, cost_bps=10, slippage_bps=5)
    assert costly["net"].sum() < free["net"].sum()


def test_long_short_is_dollar_neutral(prices):
    weights = rank_long_short(prices.pct_change(20).dropna())
    assert np.allclose(weights.sum(axis=1), 0.0)


def test_walk_forward_has_no_overlap():
    for train, test in walk_forward_splits(500, train_size=200, test_size=50, embargo=5):
        assert train.max() + 5 < test.min()


def test_metrics_on_known_series():
    r = pd.Series([0.1, -0.5, 0.2])
    assert np.isclose(max_drawdown(r), -0.5)
    assert np.isnan(sharpe_ratio(pd.Series([0.01] * 10)))
