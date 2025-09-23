"""Interfaces for market data providers."""

from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import date
from typing import Sequence

import pandas as pd


class MarketDataProvider(ABC):
    """Abstract provider that fetches historical market data."""

    @abstractmethod
    def fetch_price_history(
        self,
        tickers: Sequence[str],
        start_date: date,
        end_date: date,
        fields: Sequence[str],
        frequency: str = "1d",
    ) -> pd.DataFrame:
        """Return a dataframe with at least ticker/timestamp columns."""

        raise NotImplementedError
