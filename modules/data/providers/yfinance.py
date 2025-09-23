"""Provider using the `yfinance` package as a backend."""

from __future__ import annotations

from datetime import date
from typing import Sequence

import pandas as pd

from .base import MarketDataProvider


class YFinanceProvider(MarketDataProvider):
    """Fetch price data using `yfinance` with defensive fallbacks."""

    def __init__(self, auto_adjust: bool = True) -> None:
        self.auto_adjust = auto_adjust

    def fetch_price_history(
        self,
        tickers: Sequence[str],
        start_date: date,
        end_date: date,
        fields: Sequence[str],
        frequency: str = "1d",
    ) -> pd.DataFrame:
        try:
            import yfinance as yf
        except ImportError as exc:  # pragma: no cover - depends on optional package
            raise RuntimeError(
                "yfinance package is required for YFinanceProvider; install with `pip install yfinance`."
            ) from exc

        data = yf.download(
            tickers=list(tickers),
            start=start_date.isoformat(),
            end=end_date.isoformat(),
            interval=frequency,
            auto_adjust=self.auto_adjust,
            progress=False,
        )

        if isinstance(data.columns, pd.MultiIndex):
            data = data.stack(level=0).reset_index().rename(columns={"level_1": "ticker"})
        else:
            data = data.reset_index()
            data["ticker"] = tickers[0] if tickers else ""

        return data
