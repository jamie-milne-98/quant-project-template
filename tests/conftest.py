import numpy as np
import pandas as pd
import pytest


@pytest.fixture
def prices() -> pd.DataFrame:
    """Synthetic geometric random-walk prices for 5 assets over 300 business days."""
    rng = np.random.default_rng(0)
    idx = pd.bdate_range("2020-01-01", periods=300)
    rets = rng.normal(0.0003, 0.01, size=(len(idx), 5))
    return pd.DataFrame(100 * np.exp(np.cumsum(rets, axis=0)), index=idx, columns=list("ABCDE"))
