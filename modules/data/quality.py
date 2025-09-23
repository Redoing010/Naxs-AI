"""Data quality utilities for ingested market data."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import pandas as pd

from .contracts import ColumnQuality, DataQualitySummary


@dataclass
class DataQualityAnalyzer:
    """Compute quality metrics for canonicalised price frames."""

    value_columns: Sequence[str] = ("open", "high", "low", "close", "volume")
    timestamp_column: str = "timestamp"
    entity_column: str = "ticker"

    def evaluate(self, frame: pd.DataFrame) -> DataQualitySummary:
        if frame.empty:
            return DataQualitySummary(
                row_count=0,
                missing_ratio=0.0,
                duplicate_ratio=0.0,
                column_quality=[],
            )

        row_count = int(len(frame))
        duplicate_ratio = float(frame.duplicated(subset=[self.entity_column, self.timestamp_column]).mean())
        missing_ratio = float(frame.isna().sum().sum() / (row_count * frame.shape[1]))

        column_quality = []
        for column in self.value_columns:
            if column not in frame.columns:
                continue
            column_values = frame[column]
            total = len(column_values)
            missing = column_values.isna().sum()
            zero_ratio = float((column_values == 0).sum() / total) if total else 0.0
            column_quality.append(
                ColumnQuality(
                    column=column,
                    missing_ratio=float(missing / total) if total else 0.0,
                    zero_ratio=zero_ratio,
                )
            )

        start_timestamp = pd.to_datetime(frame[self.timestamp_column]).min()
        end_timestamp = pd.to_datetime(frame[self.timestamp_column]).max()

        return DataQualitySummary(
            row_count=row_count,
            missing_ratio=missing_ratio,
            duplicate_ratio=duplicate_ratio,
            column_quality=tuple(column_quality),
            start_timestamp=start_timestamp.to_pydatetime() if pd.notna(start_timestamp) else None,
            end_timestamp=end_timestamp.to_pydatetime() if pd.notna(end_timestamp) else None,
        )
