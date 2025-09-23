# Layer Dependency Overview

This document captures the directional dependencies between layers in the NAXS quantitative research assistant. It reflects the decoupling principles defined during the planning phase and provides a quick reference for onboarding and impact analysis.

## Layer Stack

1. **Foundation**
   - Shared contracts, configuration utilities, logging and tracing facilities.
   - Offers lightweight SDKs that are dependency-free for upper layers.

2. **Data Platform**
   - Data ingestion, quality checks, replay services.
   - Consumes only foundation utilities and exposes versioned data views.

3. **Quant Core**
   - Factor computation, strategy composition, backtesting engines.
   - Depends on foundation contracts and data platform snapshots.

4. **Intelligence**
   - Agent planners, analytics aggregators, preference modelling.
   - Interacts with quant core via façade APIs and consumes foundation telemetry.

5. **Delivery**
   - Reporting pipelines, user interfaces, external APIs.
   - Restricted to intelligence façades and shared contracts.

## Dependency Rules

- Upper layers **never** call across siblings; communication must flow downward via contracts.
- Interfaces exposed upward must be documented under `docs/specs` and versioned.
- Cross-cutting services (logging, configuration, secrets) are offered by the foundation layer and injected where necessary.
- Each dependency change triggers an architecture review and an update to this map.

## Review Checklist

- [ ] Is the proposed dependency unidirectional?
- [ ] Does the callee provide a documented contract?
- [ ] Are telemetry and audit requirements satisfied through foundation/common components?
- [ ] Have tests been identified to protect the dependency (unit/integration/e2e)?

Maintain this file whenever a new module is introduced or an interface boundary changes.
