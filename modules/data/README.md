# Data Module

Responsible for ingestion, standardisation, quality checks, and replay/export capabilities.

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
