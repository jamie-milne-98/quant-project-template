"""Plotting helpers that save straight to reports/figures."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

FIG_DIR = Path(__file__).resolve().parents[2] / "reports" / "figures"


def plot_equity_curve(returns: pd.Series, title: str = "Equity curve", save_as: str | None = None):
    """Plot compounded equity; optionally save to reports/figures/<save_as>.png."""
    fig, ax = plt.subplots(figsize=(10, 4))
    (1 + returns).cumprod().plot(ax=ax)
    ax.set_title(title)
    ax.set_ylabel("Growth of 1")
    ax.grid(alpha=0.3)
    if save_as:
        FIG_DIR.mkdir(parents=True, exist_ok=True)
        fig.savefig(FIG_DIR / f"{save_as}.png", dpi=150, bbox_inches="tight")
    return fig, ax
