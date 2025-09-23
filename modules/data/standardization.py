"""Utilities for standardising raw market data frames."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import timezone
from typing import Mapping, MutableMapping, Optional

import pandas as pd

REQUIRED_COLUMNS = ("timestamp", "ticker", "open", "high", "low", "close", "volume")


@dataclass
class PriceDataStandardizer:
    """Normalise provider specific frames to the canonical schema."""

    column_mapping: Mapping[str, str] = None
    timezone: Optional[timezone] = timezone.utc

    def __post_init__(self) -> None:
        if self.column_mapping is None:
            self.column_mapping = {
                "datetime": "timestamp",
                "date": "timestamp",
                "symbol": "ticker",
                "adj_close": "close",
                "adjclose": "close",
                "value": "close",
            }

    def _rename_columns(self, frame: pd.DataFrame) -> pd.DataFrame:
        # Apply canonical lower-case names and custom mapping.
        renamed = frame.copy()
        renamed.columns = [col.lower() for col in renamed.columns]
        rename_map: MutableMapping[str, str] = {}
        for original, replacement in self.column_mapping.items():
            original_lower = original.lower()
            if original_lower in renamed.columns and replacement not in rename_map:
                rename_map[original_lower] = replacement
        renamed = renamed.rename(columns=rename_map)
        return renamed

    def _coerce_timestamp(self, frame: pd.DataFrame) -> pd.DataFrame:
        if "timestamp" not in frame.columns:
            raise ValueError("standardised frame must contain a 'timestamp' column")
        timestamps = pd.to_datetime(frame["timestamp"], utc=False, errors="coerce")
        if self.timezone:
            if timestamps.dt.tz is None:
                timestamps = timestamps.dt.tz_localize(
                    self.timezone, ambiguous="NaT", nonexistent="shift_forward"
                )
            else:
                timestamps = timestamps.dt.tz_convert(self.timezone)
        else:
            if timestamps.dt.tz is None:
                timestamps = timestamps.dt.tz_localize(timezone.utc)

        timestamps = timestamps.dt.tz_convert(timezone.utc).dt.tz_localize(None)
        frame = frame.copy()
        frame["timestamp"] = timestamps
        frame = frame.dropna(subset=["timestamp"])
        return frame

    def _select_and_order(self, frame: pd.DataFrame) -> pd.DataFrame:
        missing = [column for column in REQUIRED_COLUMNS if column not in frame.columns]
        if missing:
            raise ValueError(f"missing required columns: {missing}")
        ordered = frame.loc[:, REQUIRED_COLUMNS]
        ordered = ordered.sort_values(["ticker", "timestamp"])
        return ordered.reset_index(drop=True)

    def standardize(self, frame: pd.DataFrame) -> pd.DataFrame:
        """Return a frame with canonical columns, timezone, and ordering."""

        renamed = self._rename_columns(frame)
        coerced = self._coerce_timestamp(renamed)
        ordered = self._select_and_order(coerced)
        for numeric_col in ("open", "high", "low", "close", "volume"):
            ordered[numeric_col] = pd.to_numeric(ordered[numeric_col], errors="coerce")
        ordered = ordered.dropna(subset=["open", "high", "low", "close"])
        ordered["volume"] = ordered["volume"].fillna(0)
        return ordered
