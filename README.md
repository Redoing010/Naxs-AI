# NAXS Quantitative Research Assistant

This repository tracks the engineering blueprint for building the NAXS end-to-end quantitative research assistant. It converts the strategic architecture and milestone plan into an actionable directory layout with documentation and operational placeholders.

## Repository Layout
```
configs/                # Environment presets, thresholds (to be populated)
docs/                   # Architecture, specs, project plan, WBS
modules/                # Service modules (data, factors, backtest, agent, report, preference)
ops/                    # Operational scripts (data pulls, bundles, DQ, OSS sync)
services/               # External service entry points (e.g., market API)
reports/                # Generated reports, data quality outputs
tests/                  # Unit/integration/e2e test scaffolding
```

## Getting Started
1. Review `docs/project-plan.md` and `docs/wbs.md` for scope and sequencing.
2. Flesh out contracts in `docs/specs` before implementing cross-module integrations.
3. Use the placeholders in `ops/` as starting points for automation once data sources are accessible.

## Next Steps
- Implement data ingestion for the M0 milestone.
- Formalise API schemas and workflow DSL grammar.
- Establish CI/CD and testing pipelines aligned with the WBS tasks.

## Contributing
Please create issues referencing the relevant WBS identifiers (e.g., `wbs:B1.1`). All cross-layer changes must undergo architecture review and include updates to the coupling map.
