# Project Name

> One-line summary: what this project asks, and the headline answer.

[![CI](https://github.com/jamie-milne-98/quant-project-template/actions/workflows/ci.yml/badge.svg)](https://github.com/jamie-milne-98/quant-project-template/actions/workflows/ci.yml)

A template for data science and quantitative research projects. Click **Use this template** on GitHub to start a new project from it.

## Executive summary

- **Question:** _What are you testing?_
- **Data:** _Source, universe, sample period._
- **Method:** _Features, model, validation scheme._
- **Result:** _Out-of-sample Sharpe / accuracy / etc., after costs._
- **Caveats:** _What could make this wrong?_

## Key results

| Metric | In-sample | Out-of-sample |
|---|---|---|
| Annual return | | |
| Annual volatility | | |
| Sharpe ratio | | |
| Max drawdown | | |

_Add the main chart from `reports/figures/` here._

## Project structure

```
├── .github/workflows/   CI: lint (ruff) and tests (pytest) on every push
├── config/              YAML config: tickers, dates, hyperparameters, costs
├── data/                Git-ignored, local only
│   ├── raw/             Immutable original dumps
│   ├── interim/         Intermediate transformed data
│   └── processed/       Final datasets for modelling / backtesting
├── docs/                Methodology, maths, strategy specs
├── notebooks/           Exploration, numbered (01_eda.ipynb, ...)
├── reports/             Generated figures, tear sheets, PDFs
├── src/                 Reusable Python package
│   ├── data/            Fetchers, cleaning, survivorship-bias checks
│   ├── features/        Alpha factors, indicators, feature engineering
│   ├── models/          Models, walk-forward splits, signal generation
│   ├── backtest/        Execution simulation, costs, slippage, metrics
│   └── utils/           Config, logging, plotting
├── tests/               Unit tests, including look-ahead bias checks
├── .env.example         Template for API keys
└── pyproject.toml       Dependencies and tool config
```

## Setup

```bash
git clone https://github.com/jamie-milne-98/quant-project-template.git
cd quant-project-template
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev,ml,notebooks]"
cp .env.example .env        # then add your API keys
pre-commit install
```

## Usage

```bash
pytest                      # run tests
ruff check . && ruff format .
jupyter lab                 # notebooks import from src/
```

```python
from src.utils.config import load_config
from src.features.technical import momentum
from src.models.signals import rank_long_short
from src.backtest.engine import run_backtest
from src.backtest.metrics import summary

cfg = load_config()
# prices = ...  (load from data/processed)
weights = rank_long_short(momentum(prices, 63))
result = run_backtest(
    weights, prices.pct_change(), cost_bps=cfg["backtest"]["transaction_cost_bps"]
)
print(summary(result["net"]))
```

## Research hygiene

- **Look-ahead bias:** `tests/test_lookahead.py` changes future data and checks that past feature values do not move. Register every new feature there. The backtester applies weights with a one-period lag.
- **Survivorship bias:** build the universe point-in-time and include delisted assets (`src/data/validation.py`).
- **Overfitting:** use walk-forward validation with an embargo (`src/models/validation.py`), keep a final hold-out period untouched, and record how many variants you tried.
- **Costs:** report results after transaction costs and slippage, set in `config/config.yaml`.
- **Reproducibility:** set seeds in config, keep raw data immutable, and keep notebooks free of logic that `src/` should own.

## License

MIT
