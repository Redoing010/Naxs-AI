"""Ingestion service orchestrating provider, standardiser, and storage."""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from .contracts import PriceIngestionRequest, PriceIngestionResult
from .providers.base import MarketDataProvider
from .quality import DataQualityAnalyzer
from .standardization import PriceDataStandardizer
from .storage import PartitionedParquetStorage


@dataclass
class PriceIngestionService:
    """Run an end-to-end ingestion workflow for price data."""

    provider: MarketDataProvider
    storage: PartitionedParquetStorage
    standardizer: PriceDataStandardizer
    quality_analyzer: DataQualityAnalyzer

    def run(self, request: PriceIngestionRequest) -> PriceIngestionResult:
        raw_frame = self.provider.fetch_price_history(
            tickers=request.tickers,
            start_date=request.start_date,
            end_date=request.end_date,
            fields=request.fields,
            frequency=request.frequency,
        )

        if raw_frame.empty:
            canonical_frame = pd.DataFrame(columns=("timestamp", "ticker", *request.fields))
        else:
            canonical_frame = self.standardizer.standardize(raw_frame)

        data_quality = self.quality_analyzer.evaluate(canonical_frame)
        artefact_paths = self.storage.write_batch(canonical_frame, snapshot_id=request.snapshot_id)

        return PriceIngestionResult(
            request=request,
            artefact_paths=tuple(artefact_paths),
            data_quality=data_quality,
        )
