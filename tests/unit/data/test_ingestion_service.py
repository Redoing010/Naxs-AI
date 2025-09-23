from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory

import pandas as pd

from modules.data import (
    DataQualityAnalyzer,
    PartitionedParquetStorage,
    PriceDataStandardizer,
    PriceIngestionRequest,
    PriceIngestionService,
)
from modules.data.providers.base import MarketDataProvider


class FakeProvider(MarketDataProvider):
    def __init__(self, frame: pd.DataFrame) -> None:
        self._frame = frame

    def fetch_price_history(self, tickers, start_date, end_date, fields, frequency="1d"):
        return self._frame


def test_ingestion_service_creates_snapshot_and_manifest():
    raw_frame = pd.DataFrame(
        {
            "date": ["2024-01-01", "2024-01-02", "2024-01-01", "2024-01-02"],
            "symbol": ["AAA", "AAA", "BBB", "BBB"],
            "open": [10.0, 10.5, 20.0, 20.5],
            "high": [10.5, 11.0, 21.0, 21.5],
            "low": [9.8, 10.2, 19.5, 20.1],
            "close": [10.2, 10.7, 20.3, 20.9],
            "volume": [1000, 2000, 3000, None],
        }
    )

    provider = FakeProvider(raw_frame)
    standardizer = PriceDataStandardizer()
    analyzer = DataQualityAnalyzer()

    with TemporaryDirectory() as tmpdir:
        storage = PartitionedParquetStorage(root=Path(tmpdir), dataset="prices")
        service = PriceIngestionService(
            provider=provider,
            storage=storage,
            standardizer=standardizer,
            quality_analyzer=analyzer,
        )

        request = PriceIngestionRequest(
            tickers=("AAA", "BBB"),
            start_date=date(2024, 1, 1),
            end_date=date(2024, 1, 2),
            metadata={"test": True},
        )

        result = service.run(request)

        assert len(result.artefact_paths) == 2
        for path in result.artefact_paths:
            assert path.exists()
            assert path.suffix in {".parquet", ".csv"}

        manifest = result.manifest()
        assert manifest["dataset"] == "prices"
        assert manifest["tickers"] == ["AAA", "BBB"]
        assert manifest["data_quality"]["row_count"] == 4
