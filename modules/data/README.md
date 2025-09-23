# Data Module

Responsible for ingestion, standardisation, quality checks, and replay/export capabilities.

## Implemented services

- `PriceIngestionService` orchestrates provider fetch → canonicalisation → storage →
  data quality reporting.
- `PriceDataStandardizer` harmonises provider frames into the canonical schema defined in
  `docs/schema.md` (timestamp/ticker/OHLCV).
- `DataQualityAnalyzer` produces aggregated metrics used by the DQ report jobs.
- `PartitionedParquetStorage` persists snapshots into partitioned directories compatible
  with downstream replay/export tasks.

See `ops/pull_prices.py` for a reference CLI that wires these components together.

## Sub-packages
- `ingestion/`: Market, fundamentals, alternative datasets.
- `quality/`: Data quality metrics and reporting.
- `replay/`: Snapshot management and deterministic replays.
- `calendar/`: Trading calendar utilities.

## Key Interfaces
- `DataSnapshotService`
- `DataQualityReporter`
- `TradingCalendarProvider`

Refer to `docs/specs/data-contracts` for schema contracts.
