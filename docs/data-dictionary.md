# Data Dictionary (Draft)

This living document defines business semantics for the canonical datasets.

## `trading_calendar`
- **trade_date**: Official exchange trading date in YYYY-MM-DD.
- **is_trading_day**: Boolean flag; `false` for weekends/holidays.
- **next_trading_date**: Pre-computed next open trading date for scheduling convenience.

## `daily_bars`
- **symbol**: Composite code `EXCHANGE.TICKER` aligning with factor inputs.
- **open/high/low/close**: Adjusted OHLC prices using backward adjustment.
- **volume**: Trading volume in shares.
- **turnover**: Cash traded in quote currency.
- **adjust_factor**: Factor to convert raw prices to adjusted prices.

## `fundamentals`
- **metric**: One of the controlled vocabulary defined in `docs/specs/data-contracts/snapshots/fundamental_metrics.yaml` (to be added).
- **value**: Numeric value expressed in reporting currency. Currency conversion handled downstream.
- **publish_date**: Disclosure date for as-of joins to avoid look-ahead bias.

## Governance Notes
- Every field change must be accompanied by lineage updates and backfill plans.
- The data stewardship squad owns accuracy SLAs (freshness <= T+1 for daily bars).
- Refer to `reports/dq/` for historical anomaly investigations.
