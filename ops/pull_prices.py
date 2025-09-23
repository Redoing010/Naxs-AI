"""Pull and persist price data snapshots for the NAXS data platform."""

from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path
from typing import Sequence

import pandas as pd

from modules.data import (
    DataQualityAnalyzer,
    PartitionedParquetStorage,
    PriceDataStandardizer,
    PriceIngestionRequest,
    PriceIngestionService,
)
from modules.data.providers.base import MarketDataProvider
from modules.data.providers.yfinance import YFinanceProvider


class CSVFileProvider(MarketDataProvider):
    """Simple provider reading pre-downloaded CSV price data."""

    def __init__(self, path: Path) -> None:
        self.path = path

    def fetch_price_history(
        self,
        tickers: Sequence[str],
        start_date,  # type: ignore[override]
        end_date,  # type: ignore[override]
        fields: Sequence[str],
        frequency: str = "1d",
    ) -> pd.DataFrame:
        frame = pd.read_csv(self.path)
        if "ticker" not in frame.columns:
            if not tickers:
                raise ValueError("CSV provider requires either a ticker column or explicit tickers")
            frame["ticker"] = tickers[0]
        return frame


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tickers", required=True, help="Comma separated list of tickers")
    parser.add_argument("--start", required=True, help="Start date in YYYY-MM-DD format")
    parser.add_argument("--end", required=True, help="End date in YYYY-MM-DD format")
    parser.add_argument(
        "--provider",
        choices=("csv", "yfinance"),
        default="csv",
        help="Source provider to use",
    )
    parser.add_argument(
        "--csv-path",
        type=Path,
        help="Path to CSV file when using the csv provider",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("reports/runs"),
        help="Directory where parquet snapshots will be stored",
    )
    parser.add_argument("--dataset", default="prices", help="Dataset name for storage")
    parser.add_argument(
        "--manifest-path",
        type=Path,
        help="Optional path to write the manifest JSON",
    )
    parser.add_argument(
        "--auto-adjust",
        action="store_true",
        help="Enable yfinance auto-adjust when using the yfinance provider",
    )
    return parser.parse_args(argv)


def build_provider(args: argparse.Namespace) -> MarketDataProvider:
    if args.provider == "csv":
        if not args.csv_path:
            raise SystemExit("--csv-path is required for csv provider")
        return CSVFileProvider(path=args.csv_path)
    return YFinanceProvider(auto_adjust=args.auto_adjust)


def main(argv: Sequence[str] | None = None) -> None:
    args = parse_args(argv)
    tickers = [ticker.strip() for ticker in args.tickers.split(",") if ticker.strip()]
    start_date = datetime.fromisoformat(args.start).date()
    end_date = datetime.fromisoformat(args.end).date()

    provider = build_provider(args)
    storage = PartitionedParquetStorage(root=args.output_dir, dataset=args.dataset)
    standardizer = PriceDataStandardizer()
    quality_analyzer = DataQualityAnalyzer()

    service = PriceIngestionService(
        provider=provider,
        storage=storage,
        standardizer=standardizer,
        quality_analyzer=quality_analyzer,
    )

    request = PriceIngestionRequest(
        tickers=tickers,
        start_date=start_date,
        end_date=end_date,
        metadata={"provider": args.provider},
    )

    result = service.run(request)

    manifest = result.manifest()
    print(json.dumps(manifest, indent=2, default=str))

    if args.manifest_path:
        args.manifest_path.parent.mkdir(parents=True, exist_ok=True)
        args.manifest_path.write_text(json.dumps(manifest, indent=2, default=str))


if __name__ == "__main__":
    main()
