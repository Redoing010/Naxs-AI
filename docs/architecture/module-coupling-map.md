# Module Coupling Map

The table below keeps track of coupling risks across modules and the mitigation strategy tied to each iteration. Update it before each milestone review.

| Producer Layer | Consumer Layer | Integration Surface | Coupling Risk | Mitigation / Owner | Status |
| -------------- | -------------- | ------------------- | ------------- | ------------------ | ------ |
| Data Platform / `ingestion` | Quant Core / `factors` | `DataSnapshotService.get_factor_inputs` | Schema drift, late arriving data | Versioned schemas, snapshot replay owner: Data Platform TL | Open |
| Quant Core / `backtest` | Intelligence / `agent` | `QuantWorkflow.run_backtest` | Long-running jobs affecting SLA | Async execution + job tracker, owner: Quant Core TL | Open |
| Intelligence / `analytics` | Delivery / `reporting` | `ReportBundle` contract | Missing evidence chain linking | Contract validation & automated report tests, owner: Intelligence TL | Planned |
| Intelligence / `preference` | Quant Core / `strategies` | `PreferenceUpdateEvent` | Feedback loop oscillation | Rate limiting + Bayesian smoothing, owner: Preference squad | Planned |
| Delivery / `interfaces` | External Clients | `/market-api` OpenAPI | Backward incompatible releases | API versioning + canary deploys, owner: Platform squad | Planned |

## Review Process
1. Identify the modules touched in the iteration and update the coupling map.
2. Check whether new interfaces require specs under `docs/specs`.
3. Capture mitigation progress during milestone demos.
4. Archive resolved risks with reference to the release tag.

Historical records should be appended below this section with a sub-heading per release (e.g., `## Release v0.1`).
