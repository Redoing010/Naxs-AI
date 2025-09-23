# Preference Module

Manages feedback ingestion, user profiling, and adaptive strategy weighting.

## Functions
- Capture explicit ratings and implicit behaviour signals.
- Maintain user preference models (risk, sector bias, holding period).
- Update factor/strategy weights using Bayesian or reinforcement learning techniques.
- Trigger drift alerts and retraining workflows when distributions shift.

Integration references:
- Feedback API spec (planned) under `docs/specs/service-apis`.
- Work packages in `docs/wbs.md` section G.
