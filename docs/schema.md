# Canonical Data Schema (Draft)

This draft captures the initial schema decisions required to bring the NAXS data foundation to life. It should be refined once the MVP extraction scripts are implemented.

## Core Entities

### Trading Calendar (`trading_calendar`)
| Field | Type | Description | Notes |
| ----- | ---- | ----------- | ----- |
| `trade_date` | `date` | Exchange trading date | Primary key |
| `is_trading_day` | `bool` | Flag indicating open markets | Sourced from exchange calendar |
| `next_trading_date` | `date` | Next valid trading day | Supports scheduling |

### Daily Market Snapshot (`daily_bars`)
| Field | Type | Description | Notes |
| ----- | ---- | ----------- | ----- |
| `symbol` | `string` | Security identifier (ticker) | Normalised using exchange code |
| `trade_date` | `date` | Trading date | Partition key |
| `open` | `decimal` | Open price | Adjusted for splits (backward) |
| `high` | `decimal` | High price |  |
| `low` | `decimal` | Low price |  |
| `close` | `decimal` | Close price |  |
| `volume` | `decimal` | Total volume | Standard lot |
| `turnover` | `decimal` | Turnover | Optional |
| `adjust_factor` | `decimal` | Adjustment factor | Enables forward/backward adjustment |

### Fundamental Snapshot (`fundamentals`)
| Field | Type | Description | Notes |
| ----- | ---- | ----------- | ----- |
| `symbol` | `string` | Security identifier |  |
| `report_period` | `date` | Financial report period |  |
| `publish_date` | `date` | Official disclosure date | Used for as-of joins |
| `metric` | `string` | Metric name | Normalised list in data dictionary |
| `value` | `decimal` | Metric value | Stored in reporting currency |

## Versioning & Metadata

- Every dataset must carry `dataset_version`, `ingested_at`, and `source_system` fields.
- Use semantic versioning (`major.minor.patch`) to describe backwards-incompatible changes.
- Snapshot metadata lives alongside the Parquet files as JSON sidecars.

## Quality Metrics

For each load, compute:
- Missing value ratio per field.
- Extreme value detection (MAD-based) for numeric fields.
- Cross-dataset alignment checks (e.g., price vs factor availability).

Results should be stored under `reports/dq/` and linked in runbooks.
